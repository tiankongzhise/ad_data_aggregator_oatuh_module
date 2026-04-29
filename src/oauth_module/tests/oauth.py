from oauth_module.oauth_service.create_oauth_url import create_oauth_url
from oauth_module.oauth_service.get_oauth_code import get_oauth_code

def test_create_douyin_oauth_url():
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

def test_get_oauth_code(oauth_info: dict):
    oauth_code = get_oauth_code(oauth_info)
    print(oauth_code)

def test_create_baidu_oauth_url():
    platform = 'baidu'
    user_company_name = '东莞市科创技工学校'
    recall_service_user_name = 'root'
    kwargs = {
        'appId': '006e60b73e02f1c3e57f864944a7dd4f',
    }
    oauth_url,oauth_info = create_oauth_url(platform, user_company_name, recall_service_user_name, **kwargs)
    print(oauth_url)
    print(oauth_info)
if __name__ == '__main__':
    oauth_info ={'idempotency_key': '1777455741', 'platform': 'baidu', 'platform_id': 2, 'user_tag': 1, 'recall_service_user_id': '63ec24d1dbc5c9f406e84d93760db787'}
    # test_create_oauth_url()
    test_get_oauth_code(oauth_info)
    # test_create_baidu_oauth_url()