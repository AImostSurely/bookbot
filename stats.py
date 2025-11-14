def count_words(input):
    split_input = input.split()
    return len(split_input)

def count_characters(input):
    counted_chars = {}
    for char in input.lower():
        if char not in counted_chars.keys():
            counted_chars[char] = 1
        else:
            counted_chars[char] += 1
    return counted_chars

def sort_counted_chars(dict):
    sorted_list = []
    for char in dict.keys():
        sorted_list.append({"char": char, "num": dict[char]})

    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

def sort_on(items):
    return items["num"]