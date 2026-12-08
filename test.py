class Solution:
    def threeSum(nums):
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums(i - 1):
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = num + nums[l] + nums[r]
            if threeSum > 0:
                r -= 1
            elif threeSum < 0:
                l += 1
            else:
                res.append([num, nums[l], nums[r]])

                while l < r and nums[l] == nums[l -1]:
                    l += 1

        return res
            