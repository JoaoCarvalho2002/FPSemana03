from collections import deque

givennumbers=input().split()

numberstack=deque()    

for i in givennumbers:
        numberstack.append(int(i))

print(numberstack)

while len(numberstack):
    pop=numberstack.pop()
    print(pop*2)