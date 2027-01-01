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

def divide_into_pages_dict(_dict, page_size = 6):
    items = list(_dict.items())
    return [dict(items[i:i+page_size]) for i in range(0, len(items), page_size)]

def divide_into_pages_list(_list, page_size = 6):
    return list(_list[i:i+page_size] for i in range(0, len(_list), page_size))