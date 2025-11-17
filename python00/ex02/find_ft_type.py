def all_thing_is_obj(object: any) -> int:
    _type = type(object)
    res = None

    match object:
        case str():
            res = f"{object} is in the kitchen : {_type}"
        case list():
            res = f"List : {_type}"
        case tuple():
            res = f"Tuple : {_type}"
        case set():
            res = f"Set : {_type}"
        case dict():
            res = f"Dict : {_type}"
        case _:
            res = "Type not found"
            
    if res is not None:
        print(res)
    return 42