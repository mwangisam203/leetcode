def threeSum(nums):
    nums.sort()
    res = []

    for i, num in enumerate(nums):
        if i > 0 and num == nums[i -1]:
            continue

        left, right = i + 1, len(nums) - 1
        while left < right:
            sum = num + nums[left] + nums[right]

            if sum > 0:
                right -= 1
            elif sum < 0:
                left += 1
            else:
                res.append([num, nums[left], nums[right]])
                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1

    return res
            

     