import httpx
from ..config import config
from dotenv import load_dotenv
import os
import json
load_dotenv()
def get_oauth_code(oauth_info: dict,oauth_code_query_url:str | None = None) -> str:
    platform = oauth_info['platform']
    platform_id = oauth_info['platform_id']
    user_tag = oauth_info['user_tag']
    recall_service_user_id = oauth_info['recall_service_user_id']
    idempotency_key = oauth_info['idempotency_key']
    query_url = oauth_code_query_url or config.default_oauth_code_query_url
    jwt = os.getenv('RECALL_SERVICE_CURRENT_JWT')
    headers = {
        'Authorization': f'Bearer {jwt}'
    }
    params = {
        'platform': platform_id,
        'user_tag': user_tag,
        'recall_service_user_id': recall_service_user_id,
        'idempotency_key': idempotency_key,
    }
    response = httpx.get(query_url, headers=headers, params=params)
    response.raise_for_status()
    if platform == 'douyin':
        params_str = response.json()['data']['params']
        params = json.loads(params_str)
        return params['auth_code']
    elif platform == 'baidu':
        params_str = response.json()['data']['params']
        params = json.loads(params_str)
        return params['authCode']
    elif platform == 'tencent':
        params_str = response.json()['data']['params']
        params = json.loads(params_str)
        return params['authorization_code']
    else:
        raise ValueError(f'platform {platform} is not supported')
