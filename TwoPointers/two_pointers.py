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
