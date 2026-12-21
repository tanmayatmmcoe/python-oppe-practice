import os
os.system('cls')

def most_frequent_character(Text):
    max_count = 0
    freq = {}
    for char in Text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
        
    max_char = ""
    max_count = 0
    for char in Text:
        if char in freq:
            freq[char] > max_count
            max_count = freq[char]
            max_char = char
    return max_char, max_count
 
Text = input("Enter the Text: ")
char, count = most_frequent_character(Text)
print("The most frequent character in the Text is", char)
print("The most frequent character have", count, "character")