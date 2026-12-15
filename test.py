def topK(nums, k):

    counts = {}

    for n in nums:
        counts[n] = counts.get(n, 0) + 1

    buckets = [[] for _ in range(len(nums) + 1)]

    for number, freq in counts.items():
        buckets[freq].append(number)

    res = []

    for freq in range(len(nums) -1, 0, -1):
        for number in buckets[freq]:
            res.append[number]

            if len(res) == k:
                return res
            