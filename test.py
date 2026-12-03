def conseq(nums):
    numSet = set(nums)
    longest = 0

    for n in numSet:
        if (n - 1) not in numSet:
            length = 0
        while (n + length) in numSet:
            length += 1
            continue
        longest = max(length, longest)
    return longest

print(conseq([1, 0, 3, 100, 2, 5, 200, 4]))
            
