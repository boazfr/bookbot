def get_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    
    return file_contents

def get_num_words(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        
    return len(file_contents.split())

def get_char_count(text):
    result = {}
    for c in text:
        if c.lower() in result:
            result[c.lower()] += 1
        else:
            result[c.lower()] = 1
            
    return result

def sort_on(items):
    return items["num"]

def sort_by_char_count(text):
    char_count = get_char_count(text)
    result = []
    
    for char in char_count:
        if char.isalpha():
            result.append({"char": char, "num": char_count[char]})
    
    result.sort(reverse=True, key=sort_on)
    
    for item in result:
        print(f"{item["char"]}: {item["num"]}")
    return result