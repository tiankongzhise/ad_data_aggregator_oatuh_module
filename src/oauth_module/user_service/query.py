
def get_user_map()->dict:
    return {'东莞市科创技工学校':1}


def query_user_id(user_name:str)->int|None:
    user_map = get_user_map()
    return user_map.get(user_name)