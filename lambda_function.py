#addd by lambda

add = lambda a,b:a+b

print(add(2,4))


#even odd by lambda

evenodd=lambda x: 'even' if x %2==0 else 'odd'
n = int(input('enter number:-'))

print(evenodd(n))

# add=lambda a,b:a+b
# print(add(2,4))
# #map function,squaring of list 

num=[2,4,3,5]
sq=list(map(lambda x:x**2,num))
print(sq)

###exercise on map

num=[2,4,3,5]
sq=list(map(lambda x:x**2,num))
print(sq)


##q2 string to int
num=['2','3','4','5']
st=list(map(int,num))
print(st)

##q3 upper and loweer case
num=['ABRAR','MONIS','WASIQ','TAFFEM']
st=list(map(str.lower,num))
print(st)


#####filter function
#even number
nums = [2,3,4,5,6,7,8,9,10]
st=list(filter(lambda x:x%2==0,nums))
print(st)
#q2 minus filter

nums = [2,-3,4,-5,6,-7,8,-9,10]
st=list(filter(lambda x:x>0,nums))
print(st)

#q4 length greater than 4 words
nums = ['apple','banana','grape','kiwi']
st=list(filter(lambda x:len(x)>4,nums))
print(st)

