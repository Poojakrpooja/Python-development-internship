def magicString(S):
    from collections import Counter
    freq = Counter(S)
    return len(S) - max(freq.values())
print(magicString("aaabbbccdddd"))