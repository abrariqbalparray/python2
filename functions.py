#by functions we write code once then call that function whenever needed
# def add(a,b):
#     print(a+b)    

# add(10,20)



#argument passing

# def add(n1,n2):
#     print(n1+n2)

# a = int(input('enter first number:-'))
# b = int(input('enter second number:-'))    

# add(a,b)

#subtraction

# def sub(n1,n2):
#     print(n1-n2)

# a = int(input('enter first number:-'))
# b = int(input('enter second number:-'))    

# sub(a,b)
##divsion
# def div(n1,n2):
#     print(n1/n2)

# a = int(input('enter first number:-'))
# b = int(input('enter second number:-'))    

# div(a,b)
##multiplication
# def mul(n1,n2):
#     print(n1*n2)

# a = int(input('enter first number:-'))
# b = int(input('enter second number:-'))    

# mul(a,b)

##modulus

# def mod(n1,n2):
#     print(n1%n2)

# a = int(input('enter first number:-'))
# b = int(input('enter second number:-'))    

# mod(a,b)


##functions practice even odd


# def  evenodd(m):
#     if m%2==0:
#         print('even number')
#     else:
#         print('odd number') 
# n=int(input('enter an number:-'))
# evenodd(n) 


# #table
# def table(tb):
#     for i in range(1,11):
#         res =tb*i
#         print(tb,'x',i,'=',res)

# t = int(input('enter an number:-'))
# table(t)

def add(a,b):
    print(a+b)
add(12,13)    

def add(n1,n2):
    print(n1+n2)
a=int(input('enter 1st number:'))
b=int(input('enter 2 number:')) 
add(a,b)

# def evenodd(m):
#     if m%2==0:
#         print('even')
#     else:
#         print('odd')    
# n=int(input('enter number'))  
# evenodd(n)  

def table(tb):
    for i in range(1,11):
        res=tb*i
        print(tb,'x',i,'=',res)

n=int(input('enter number'))    
table(n)    