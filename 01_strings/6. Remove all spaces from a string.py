import os
os.system('cls')

def remove_spaces(Text):
    spaces = ""
    for char in Text:
        if char != " ":
            spaces += char
    return spaces


Text = input("Enter the Text: ")
print(f'The Text without Spaces will look like "{remove_spaces(Text.lower())}"')
