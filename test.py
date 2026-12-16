def topK(nums, k):
    counts = {}

    for n in nums:
        counts[n] = counts.get(n, 0) + 1

    buckets = [[] for _ in range(len(nums) + 1)]

    for number, frequency in counts.items():
        buckets[frequency].append(number)

    res = []

    for frequency in range(len(nums) -1, 0, -1):
        for number in buckets[frequency]:
            res.append(number)

            if len(res) == k:
                return res
print(topK([1, 1, 1, 2,2,3,3,3], k = 2))