def sort_on(item):
    return item["num"]

def get_num_words(text):
	words = text.split()
	return len(words)

def get_num_letters(text):
    lower_text = text.lower()
    letters = {}
    for letter in lower_text:
        if letter in letters:
            letters[letter] += 1
        else:
            letters[letter] = 1
    return letters

def sort_letters(letter_count):
    sorted_list = []
    for c in letter_count:
        count = letter_count[c]
        item = {"char": c, "num": count}
        sorted_list.append(item)
        sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list