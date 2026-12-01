def longestConsq(nums):
    numSet = set(nums)
    longest = 0

    for n in numSet:
        if (n-1) not in numSet:
            length = 0
        while (n + length) in numSet:
            length += 1
        longest = max(length, longest)

    return longest
nums = [1, 2, 4, 25, 3]
print(longestConsq(nums))


    