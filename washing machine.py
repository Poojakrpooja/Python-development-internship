minn=0
maxx=0
cap=int(input("enter the weight of clothes note:in range 0-7000 gms)")) 
if cap==minn:
    print("time est:0 min")
elif cap<=2000:
    print("time est: 25 min")
elif cap<=4000:
        print("time est: 35 min")
elif cap<=maxx:
    print("timr est :45 min")
else:
    print("overloaded!!!")