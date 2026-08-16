list = [12,13,14,15,16,17,18,19]
flag = 0
n=int(input('enter a number:'))
for l in list:
    if l==n:
        flag =1
if flag==1:
    print(n,'number exits')
else:
    print(n,'number does not exits')            