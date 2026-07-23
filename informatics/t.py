a = int(input())
p1 = a//100
b = a%100
p2 = (b%10) * 10 + b//10


c = (p1==p2)

print(abs(p1-p2) + 1)