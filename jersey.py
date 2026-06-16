r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))
a = list(map(int, input("Enter elements: ").split()))
m = [a[i*c:(i+1)*c] for i in range(r)]
lucky = max(sum(x) for x in m) + max(sum(m[i][j] for i in range(r)) for j in range(c))
print("Lucky number:", lucky)
