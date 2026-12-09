"""First four NeetCode two-pointer exercises."""

# 1. Valid Palindrome
# Question: Is the text a palindrome after ignoring non-alphanumeric characters and case?

# Compare normalized characters at the two ends, moving inward.
def is_valid_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
# O(n) time and O(1) extra space.
# Punctuation-only and empty strings are palindromes after normalization.
# Example: "A man, a plan, a canal: Panama" returns True.
# Invariant: every character pair outside the active interval matches.

# 2. Two Sum II — Input Array Is Sorted
# Question: Return the 1-based indices of the unique pair adding to target.

# Raise the low value when the sum is small; lower the high value when it is large.
def two_sum_ii(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []
# O(n) time and O(1) extra space; returned indices are 1-based.
# Sorted order rules out all pairs on the discarded side after each move.
# Example: [2, 7, 11, 15], target 9 returns [1, 2].
# The loop condition prevents using one element twice.

# 3. 3Sum
# Question: Return each distinct triplet whose values sum to zero.

class Solution:
    def threeSum(self, nums):
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1

            while left < right:
                threeSum = num + nums[left] + nums[right]

                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1

                else:
                    res.append([num, nums[left], nums[right]])
                    right -= 1
                    left += 1

                    while left < right and nums[left] == nums[right]:
                        left += 1
        return res


class Solution:
    def threeSum(self, nums):
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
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

                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res


nums = [-4, 2, 0, -2, 2, 1, 0, -1, 5, 4]

solution = Solution()
ans = solution.threeSum(nums)

print(ans)

# Sort a copy, fix one value, then scan the suffix with two pointers.
def three_sum(nums):
    values = sorted(nums)
    triplets = []
    for i in range(len(values) - 2):
        if i > 0 and values[i] == values[i - 1]:
            continue
        if values[i] > 0:
            break
        left, right = i + 1, len(values) - 1
        while left < right:
            total = values[i] + values[left] + values[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([values[i], values[left], values[right]])
                left += 1
                right -= 1
                while left < right and values[left] == values[left - 1]:
                    left += 1
                while left < right and values[right] == values[right + 1]:
                    right -= 1
    return triplets
# O(n^2) time; the sorted copy uses O(n) space, excluding output.
# Skip repeated anchors and pointer values so each triplet appears once.
# Example: [-1, 0, 1, 2, -1, -4] returns two distinct triplets.
# A positive anchor can stop the scan because later values are no smaller.

# 4. Container With Most Water
# Question: Return the greatest area between two height lines and the x-axis.
def maxArea(height):
    left, right = 0, len(height) - 1
    maxArea = 0

    while left < right:
        h = min(height[left], height[right])
        width = right - left
        area = h * width

        maxArea = max(maxArea, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return maxArea

height = [1,7,2,5,4,7,3,6]
print(maxArea(height))

# Move the shorter endpoint because it limits area while width shrinks.
def max_area(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        area = (right - left) * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
# O(n) time and O(1) extra space.
# Area is endpoint distance multiplied by the shorter endpoint height.
# Example: [1, 8, 6, 2, 5, 4, 8, 3, 7] returns 49.
# Equal heights may discard either endpoint; this implementation moves right.


if __name__ == "__main__":
    print(is_valid_palindrome("A man, a plan, a canal: Panama"))
    print(two_sum_ii([2, 7, 11, 15], 9))
    print(three_sum([-1, 0, 1, 2, -1, -4]))
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))


# Trapping rain water 

class Solution:
    def trap(self, height: list[int]) -> int:
        if not height:
            return 0

        l, r = 0, len(height) - 1
        leftMax, rightMax = (height[l], height[r])
        res = 0

        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]

            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res
