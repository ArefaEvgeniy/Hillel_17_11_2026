def difference(*args):
    if not args:
        return 0
    else:
        max_num = max(args)
        min_num = min(args)
        result = max_num - min_num
        result = round(result, 2)
        return result


def difference_new(*args):
    return round(max(args) - min(args), 2) if args else 0


def difference_new_2(*args):
    if not args:
        return 0
    else:
        return round(max(args) - min(args), 2)
