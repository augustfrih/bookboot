from stats import get_num_char
from stats import give_list_num
from stats import sort_num_list
from stats import number_of_words
import sys

def get_book_text(b):
    with open(b) as open_book:
        book_contents = open_book.read()

    return book_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_file = sys.argv[1]
    book_text = get_book_text(book_file)
    num_words = number_of_words(book_text)
    num_char = get_num_char(book_text)
    num_list = give_list_num(num_char)
    sort_num_list(num_list)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_file}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for entry in num_list:
       if entry["char"].isalpha():
         print(f"{entry['char']}: {entry['num']}")

main()

