def consequetiveSeq(nums):
    mySet = set(nums)
    longest = 0

    for n in nums:
        if (n-1) not in mySet:
            length = 0

            while (n + length) in mySet:
                length += 1

            longest = max(length, longest)

    return longest

print(consequetiveSeq([100, 2, 1, 3, 5, 200, 4]))