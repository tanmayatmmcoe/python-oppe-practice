import os
os.system('cls')

def first_non_repeating(Text):
    freq = {}
    for char in Text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1

    for char in Text:
        if freq[char] == 1:
            return char

    return None


Text = input("Enter the Text: ")
print(f'The first non-repeating character is "{first_non_repeating(Text)}"')