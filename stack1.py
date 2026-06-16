def balanced_pareth(exp):
    stack=[]
    pairs={'(':')','{':'}','[':']'}
    for ch in exp:
        if ch in pairs:
            stack.append(ch)
        elif ch in pairs.values():
            if not stack:
                return False
            if pairs[stack.pop()]!=ch:
                return False
    return len(stack)==0
exp="{[(a+b)*c]+d}"
result=balanced_pareth(exp)
print("Expression:",exp)
print("Result:",result)