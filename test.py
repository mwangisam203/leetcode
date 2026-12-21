def longest(nums):
    numSet = set(nums)

    for num in numSet:
        if (num - 1) not in numSet:
            length = 0

            while (num + length) in numSet:
                length += 1
            longest = max(longest, length)

    return longest