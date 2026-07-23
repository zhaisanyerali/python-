n = int(input())
k = int(input())

a = n - k%n

b = (k%n != 0)
c = (b and a) or 0
print(c)
