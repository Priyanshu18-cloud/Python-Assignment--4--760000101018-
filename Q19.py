def is_palindrome(s):
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

text = input("Enter a string: ")
print("Palindrome" if is_palindrome(text) else "Not a palindrome")
