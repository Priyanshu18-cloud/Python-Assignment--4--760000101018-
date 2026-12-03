def largest_in_list(lst):
    if not lst:
        return None
    largest = lst[0]
    for item in lst[1:]:
        if item > largest:
            largest = item
    return largest

nums = [14, 67, 23, 89, 45]
print("List:", nums)
print("Largest element:", largest_in_list(nums))
