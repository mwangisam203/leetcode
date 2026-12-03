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
