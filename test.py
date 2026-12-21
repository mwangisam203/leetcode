def twoSum(nums, target):
    l, r = 0, len(nums) - 1

    while l < r:
        totalsum = nums[l] + nums[r]

        if totalsum < target:
            l += 1
        elif totalsum > target:
            r -= 1

        else:
            return [l + 1, r + 1]

    return []

print(twoSum([2,7,5,6,9], target=7))