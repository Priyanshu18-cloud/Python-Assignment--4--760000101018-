def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels)

text = input("Enter a string: ")
print("Vowel count:", count_vowels(text))
