interior=int(input())
exterior=int(input())
total_cost=0
interior_cost=18
exterior_cost=12
if (interior!=0):
    for i in range(interior):
        area=float(input())
        total_cost+=area*interior_cost
if (exterior!=0):
    for i in range(exterior):
        area=float(input())
        total_cost+=area*exterior_cost
        print(f"total estimated cost :{total_cost:.1f}₹")
        
