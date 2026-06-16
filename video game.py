def giveResult(s1, s2, s3):
    if s1 < s2:
        return "Good"
    elif s1 >= s2 and s1 <= s3:
        return "Best"
    else:
        return "Can do better"
s1 = 10
s2 = 12
s3 = 15
print(giveResult(s1, s2, s3))