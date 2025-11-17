def NULL_not_found(object: any) -> int:
    _type = type(object)
    res = str()

    match object:
        case str() if not object:
                res = "Empty: "
        case float() if object != object:
                res = "Cheese: "
        case bool() if object is False:
                res = "Fake: "
        case int() if object == 0:
                res = "Zero: "
        case None:
            res = "Nothing: "
        case _:
            print("Type not found")
            return 1
        
    res += f"{object} {_type}"
    print(res)
    return 0