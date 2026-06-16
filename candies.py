n=10
k=5
jar=n
order=int(input("enter your order:"))
if order<=0 or  order>=n:
    print("invalid ")
else:
    jar-=order
    print("number of candies sold:",order)
    print("number of candies available:",jar)
    if(jar<=k):
        jar=n
        print("jar refilled with capacity\n")
        print("number od candies available after refilled:",jar)