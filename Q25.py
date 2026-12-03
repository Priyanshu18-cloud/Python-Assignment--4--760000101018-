def custom_len(s):
    count = 0
    for _ in s:
        count += 1
    return count

text = input("Enter a string: ")
print("Length without len():", custom_len(text))
