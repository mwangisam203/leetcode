from collections import defaultdict

def groupAnagram(strs):

    results = defaultdict(list)

    for s in strs:
        counts = [0] * 26

        for c in s:
            counts[ord(c) - ord("a")] += 1

        results[tuple(counts)].append(s)

    return list(results.values())

strs = ["act","pots","tops","cat","stop","hat"]
print(groupAnagram(strs))