n = int(input())

h = (n//3600)
m = (n - h*3600)//60
s = n - (h*3600+m*60)

ms = ''
if m<10:
    ms = '0'
ss = '' 
if s < 10:
    ss = '0' 

print(f'{h%24}:{ms + str(m)}:{ss +str(s)}')

    
