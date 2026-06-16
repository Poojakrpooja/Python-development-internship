def eval_postfix(exp):
    stack=[]
    for ch in exp:
        if ch.isdigit():
            stack.append(int(ch))
        elif ch in '+-*/':
            if len(stack)<2:
                raise ValueError("Invalid Expression")
            val1=stack.pop()
            val2=stack.pop()
            if ch=='+':
                r=val1+val2
            elif ch=='-':
                r=val1-val2
            elif ch=='*':
                r=val1*val2
            elif ch=='/':
                r=val1/val2
            stack.append(r)
    return stack[0] if stack else 0
exp="231*+9-"
result=eval_postfix(exp)
print("Expression :",exp)
print("Evaluation result:",result)