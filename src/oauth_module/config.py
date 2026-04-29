from dataclasses import dataclass,field

@dataclass
class ConfigSettings:
    platform_map:dict = field(default_factory=lambda: {
        'douyin':1,
        'baidu':2,
        'tencent':3,
    })
    platform_query_url_map:dict = field(default_factory=lambda: {
        'douyin':'https://open.oceanengine.com/audit/oauth.html',
        'baidu':'https://u.baidu.com/oauth/page/index',
        'tencent':'https://developers.e.qq.com/oauth/authorize',
    })
    default_redirect_uri:str = 'https://ad-platform-recall.hnzzzsw.com/recall'
    default_oauth_code_query_url:str = 'https://ad-platform-recall.hnzzzsw.com/api/query/latest'


config = ConfigSettings()