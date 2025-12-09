nums = [10, 20, 30, 40, 50]
minimum = min(nums)
maximum = max(nums)
result = list(map(lambda x: (x - minimum) / (maximum - minimum), nums))
print(result)
