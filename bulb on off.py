n = int(input())
bulbs = list(map(int, input().split()))
pos = list(map(int, input().split()))

total = 0
last_on = -1

for i in range(n):
    if bulbs[i] == 1:
        last_on = pos[i]
    elif last_on != -1:
        total += pos[i] - last_on
        last_on = pos[i]
print(total)