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