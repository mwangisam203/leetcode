def longestConseq(nums):
    numSet = set(nums)  
    longest = 0

    for n in nums:
        if (n - 1) not in numSet:
            length = 0

            while (n + length) in numSet:
                length += 1

            longest = max(longest, length)

    return longest

print(longestConseq([100, 1, 20, 3, 5, 2, 200, 4, 6]))




