def twoSum(nums, target):

    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

nums = [2, 7, 8, 9]
target = 9
print(twoSum(nums, target))