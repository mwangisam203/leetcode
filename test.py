def longestConseq(nums):
    numSet = set(nums)
    longest = 0

    for num in nums:
        if (num - 1) not in numSet:
            length = 0

            while (num + length) in numSet:
                length += 1

            longest = max(longest, length)

    return longest

print(longestConseq([100, 3, 4, 30, 1, 80, 2]))

