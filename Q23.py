def average_list(lst):
    if not lst:
        return 0
    return sum(lst) / len(lst)

nums = [10, 20, 30, 40, 50]
print("Average:", average_list(nums))
