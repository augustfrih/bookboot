def number_of_words(book_string):
    word_list = book_string.split()
    num_words = len(word_list)
    return num_words

def get_num_char(book_string):
    lowered_string = book_string.lower()
    counted_char = {}
    for letter in lowered_string:
        if letter in counted_char:
            counted_char[letter] += 1
        else:
            counted_char[letter] = 1
    return counted_char

def give_list_num(counted_char):
    num_dict = []
    i = 0
    for char in counted_char:
        num_dict.append({"char": char, "num": counted_char[char]})
    return num_dict

def sort_on(items):
    return items['num']

def sort_num_list(num_count_list):
    new_list = num_count_list.sort(reverse=True, key=sort_on)
    return new_list 
