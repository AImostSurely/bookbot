from stats import count_words, count_characters

def main():
    book_path = "books/frankenstein.txt"
    num_words = count_words(get_book_text(book_path))
    char_dict = count_characters(get_book_text(book_path))

    print(f"Found {num_words} total words")
    print(char_dict)

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


main()