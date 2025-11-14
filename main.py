import sys
from stats import (
    count_words, 
    count_characters, 
    sort_counted_chars
)

def main():
    # sys.argv is a list of the parameters given with the commando to run the main.py
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    num_words = count_words(get_book_text(book_path))
    char_dict = count_characters(get_book_text(book_path))
    chars_sorted_list = sort_counted_chars(char_dict)
    print_report(book_path, num_words, chars_sorted_list)

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def print_report(book_path, num_words, chars_sorted_list):
    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    for single_char_dict in chars_sorted_list:
        if single_char_dict["char"].isalpha():
            print(f"{single_char_dict["char"]}: {single_char_dict["num"]}")
                
    print("============= END ===============")

main()