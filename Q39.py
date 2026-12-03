counter = 0

def increment_counter():
    global counter
    counter += 1

increment_counter()
increment_counter()
print("Updated global counter:", counter)
