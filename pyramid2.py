n = int(input("Enter a number: "))
s = 0

for i in range(1, n+1):
    print(" " * (n - i), end="")
    for j in range(i, 0, -1):
        print(j, end="")
        s += j
    for k in range(2, i+1):
        print(k, end="")
        s += k

    print()  
print("\nSum of all numbers printed =", s)