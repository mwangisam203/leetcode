def twoSum(nums, target):

    seen = {}

    for i, num in enumerate(nums):
        compliment = target - num
        if compliment in seen:
            return [seen[compliment], i]
        seen[num] = i

    return []

print(twoSum([1, 7, 7, 9, 10], target=9))

