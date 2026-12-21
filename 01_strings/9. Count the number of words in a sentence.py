import os
os.system('cls')

def count_words(Text):
    count = 0
    in_word = False
    for char in Text:
        if char != " " and not in_word:
            count += 1
            in_word = True
        elif char == " ":
            in_word = False
    return count

Text = input("Enter the Text: ")
print(f'The Number of Words in the Sentence is {count_words(Text)}')