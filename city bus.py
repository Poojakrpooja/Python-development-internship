import math
stops=['th','ga','ic','ha','te','lu','ni','ca']
path=[800,600,750,900,1400,1200,1100,1500]
cost_per_m=5/1000
def getfare(source,dest):
    start=stops.index(source)
    end=stops.index(dest)
    if start==end:
        return "Invalid Input"
    total_dist=0
    i=start
    while i != end:
        if i>=len(stops):
            i=0
        total_dist+=path[i]
        i+=1
    cost=math.ceil(total_dist*cost_per_m)
    return cost
source=input("Enter the source stop: ").lower()
dest=input("Enter the destination stop: ").lower()
print("cost",getfare(source,dest))