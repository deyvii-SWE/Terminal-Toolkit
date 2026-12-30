def space(amount = 40):
    print("\n"*amount)

def get_option(max_option = 2, min_option = 0, text = "Option", allow_none_type = False):
    option = input(f" +- {text}: ").strip()

    if option == '':
        if allow_none_type:
            return None
        raise ValueError

    option = int(option)

    if option < min_option or option > max_option:
        raise ValueError
    
    return option

def divide_into_pages(_dict, page_size = 6):
    items = list(_dict.items())
    return [dict(_dict[i:i+page_size]) for i in range(0, len(_dict), page_size)]