import sys

def get_book_text(filepath):
	with open(filepath) as f:
		text = f.read()
		return text 

from stats import get_num_words, get_num_letters, sort_letters

def main():
	if len(sys.argv) != 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	else:
		book_path = sys.argv[1]
	text = get_book_text(book_path)
	word_count = get_num_words(text)
	letter_count = get_num_letters(text)
	sorted_letters = sort_letters(letter_count)
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	print("----------- Word Count ----------")
	print(f"Found {word_count} total words")
	print("--------- Character Count -------")
	for item in sorted_letters:
		char = item["char"]
		count = item["num"]
		if not char.isalpha():
			continue
		print(f"{char}: {count}")
	print("============= END ===============")
main()
