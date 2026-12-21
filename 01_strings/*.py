count_vowels.py
def count_vowels(text: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)


if __name__ == "__main__":
    sample = input("Enter a string: ")
    print(count_vowels(sample))
