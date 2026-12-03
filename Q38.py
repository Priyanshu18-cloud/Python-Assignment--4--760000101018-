value = "Global Value"

def test_scope():
    value = "Local Value"
    print("Inside function:", value)

test_scope()
print("Outside function:", value)
