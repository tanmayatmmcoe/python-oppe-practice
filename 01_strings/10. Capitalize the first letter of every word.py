import os
os.system('cls')

def capitalize_word(Text):
    Word = ""
    new_word = True
    for char in Text:
        if char == " ":
            Word += char
            new_word = True
        elif new_word:
            Word += char.upper()
            new_word = False
        else:
            Word += char.lower()
    return Word
Text = input("Enter the Text: ")
print(capitalize_word(Text))