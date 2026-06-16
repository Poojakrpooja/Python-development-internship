trainees=3
rounds=3
oxygen=[[0]*trainees for _ in range(rounds)]
print("enter the oxygen values(range:1-100):")
for i in range(rounds):
    print(f"\nRound{i+1}")
    for j in range(trainees):
        value=int(input(f"Oxygen value of trainee{j+1} "))
        if value<1 or value>100:
            print("invalid input")
            exit()
        oxygen[i][j]=value

average=[]
for j in range(trainees):
    total=0
    for i in range(rounds):
        total+=oxygen[i][j]
    avg=round(total/rounds)
    average.append(avg)
max_avg=max(average)
if max_avg<70:
    print("\nall trinees are unfit")
else:
    print("\output vaules:")
    for i in range(trainees):
        if average[i]==max_avg:
            print("trainees number :",i+1)
    print("highest average oxygen level:",max_avg)
