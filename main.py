import sys
from stats import get_num_words, get_text, get_char_count, sort_by_char_count

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    num_words = get_num_words(sys.argv[1])
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    text = get_text(sys.argv[1])
    sort_by_char_count(text)
    print("============= END ===============")
    
main()