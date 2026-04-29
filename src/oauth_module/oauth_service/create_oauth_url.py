from ..config import config
from ..user_service import query_user_id
from datetime import datetime
import httpx
import copy

def _map_platform_name(platform: str) -> int:
    return config.platform_map[platform]


def _map_user_company_name(user_company_name: str) -> int:
    user_id = query_user_id(user_company_name)
    if user_id is None:
        raise ValueError(f"用户{user_company_name}不存在")
    return user_id


def _map_recall_service_user_name(recall_service_user_name: str) -> str:
    with httpx.Client() as client:
        response = client.get(
            f"https://ad-platform-recall.hnzzzsw.com/api/auth/get-activate-uid?username={recall_service_user_name}"
        )
        print(response.json())
        return response.json()["data"]["uid"]


def _create_stage(
    platform: str,
    user_company_name: str,
    recall_service_user_name: str,
    idempotency_key: str,
):
    platform_id = _map_platform_name(platform)
    user_tag = _map_user_company_name(user_company_name)
    recall_service_user_id = _map_recall_service_user_name(recall_service_user_name)
    stage = f"{recall_service_user_id}_{platform_id}_{user_tag}_{idempotency_key}"
    rd= {
        'stage': stage,
        'idempotency_key': idempotency_key,
        'platform': platform,
        'platform_id': platform_id,
        'user_tag': user_tag,
        'recall_service_user_id': recall_service_user_id,
    }
    return rd


def _create_idempotency_key() -> str:
    return str(int(datetime.now().timestamp()))


def _create_douyin_params(state: str, **kwargs) -> dict:
    params = copy.deepcopy(kwargs)
    app_id = kwargs.get('app_id')
    if app_id is None:
        raise ValueError('douyin platform oauth app_id parameter is required')
    params['state'] = state
    return params
def _create_baidu_params(state: str, **kwargs) -> dict:
    params = copy.deepcopy(kwargs)
    appId = kwargs.get('appId')
    if appId is None:
        raise ValueError('baidu platform oauth appId parameter is required')
    callback = kwargs.get('callback')
    if callback is None:
        callback = config.default_redirect_uri
    params['callback'] = callback
    params['state'] = state
    params['platformId'] = 4960345965958561794
    return params
def _create_tencent_params(state: str, **kwargs) -> dict:
    params = copy.deepcopy(kwargs)
    client_id = kwargs.get('client_id')
    if client_id is None:
        raise ValueError('tencent platform oauth client_id parameter is required')
    redirect_uri = kwargs.get('redirect_uri')
    if redirect_uri is None:
        redirect_uri = config.default_redirect_uri
    account_type = kwargs.get('account_type')
    if account_type is None:
        account_type = 'ACCOUNT_TYPE_QQ'
    if account_type not in ['ACCOUNT_TYPE_QQ', 'ACCOUNT_TYPE_WECHAT']:
        raise ValueError(f'tencent platform oauth account_type parameter must be ACCOUNT_TYPE_QQ or ACCOUNT_TYPE_WECHAT,{account_type} is not valid')
    params['state'] = state
    params['account_type'] = account_type
    return params

def _create_params(platform: str, state: str, **kwargs) -> dict:
    params_map = {
        'douyin': _create_douyin_params,
        'baidu': _create_baidu_params,
        'tencent': _create_tencent_params,
    }
    return params_map[platform](state, **kwargs)


def _platform_query_url_map(platform: str) -> str:
    return config.platform_query_url_map[platform]


def create_oauth_url(
    platform: str, user_company_name: str, recall_service_user_name: str, **kwargs
) -> tuple[str, dict]:
    idempotency_key = _create_idempotency_key()
    oauth_info = _create_stage(
        platform, user_company_name, recall_service_user_name, idempotency_key
    )
    params = _create_params(platform, oauth_info.pop('stage'), **kwargs)
    platform_query_url = _platform_query_url_map(platform)
    params_list = []
    for key, value in params.items():
        params_list.append(f"{key}={value}")
    params_str = '&'.join(params_list)
    if not platform_query_url.endswith('?'):
        platform_query_url += '?'
    if params_str.startswith('&'):
        params_str = params_str[1:]

    return f"{platform_query_url}{params_str}",oauth_info

if __name__ == '__main__':
    platform = 'douyin'
    user_company_name = '东莞市科创技工学校'
    recall_service_user_name = 'root'
    kwargs = {
        'app_id': '1863717820933212',
        'material_auth': 1,
    }
    oauth_url,oauth_info = create_oauth_url(platform, user_company_name, recall_service_user_name, **kwargs)
    print(oauth_url)
    print(oauth_info)
    #https://open.oceanengine.com/audit/oauth.html?app_id=1863717820933212&state=63ec24d1dbc5c9f406e84d93760db787_1_1&material_auth=1