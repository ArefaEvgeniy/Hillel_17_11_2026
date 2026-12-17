def difference(*args):
    if not args:
        return 0
    else:
        max_num = max(args)
        min_num = min(args)
        result = max_num - min_num
        result = round(result, 2)
        return result
