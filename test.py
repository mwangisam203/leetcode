
strs = ["act","pots","tops","cat","stop","hat"]

def groupAnagram(strs):
    result = []

    for word in strs:
        counts = [0] # a.....z, 

        for char in word:
            counts[ord(char) - ord("a")]

        result[tuple(counts)].append(word)
        

    return list(result.values())




    
