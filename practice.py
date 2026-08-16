# a = 10
# b = 3
# print(a<=b)


# a=12
# b=13
# a,b=b,a
# print('=',a,'=',b)
# ist=['abrar',12,12.5,'monis']
# list[1]='tafeem'
# list.remove('abrar')
# list.append('iqbal')
# list.insert(0,90)
# list.pop(2)
# print(list)l

# #functions
# def add(e,f):
#     print(e+f)
# def sub(e,f):
#     print(e-f) 
# def div(e,f):
#     print(e/f) 
# def mul(e,f):
#     print(e*f)   
# def mod(e,f):
#     print(e%f)           
# a=int(input('Enter first number:-'))   
# b=int(input('Enter second number:-')) 
# # add(a,b)
# mod(a,b)
# #functions end
# a=20
# b=10
# c=a
# a=b
# b=c
# print(a,b)
# a=10
# b=20
# a,b=b,a
# print(a,b)

# list=[1,1.2,'string']
# print(list[0:2])
# # a=input('Enter name:-')
# # print(a)
# print(list[:2])
# print(len(list))
# print(type(list))
# a=['abrar','MONIS','tafeem']
# print(a[1].lower())
# list=(1,1.2,'string')
# # print(list)
# # print(list[0])
# list[0]='monis'
# print(list)

# # print(type(list))
# list={1,1.2,'string'}
# # print(list)
# list.add('monis')
# list.remove(1)
# # print(type(list))
# print(list)
# list=[1,1.2,'string']
# list.append('abrar')
# list.insert(0,'tafeem')
# list.remove('abrar')
# list.pop(1)
# print(list)
# dt={
#     'name':'abrar',
#     'pincode':1234

# }
# dt['pincode']=2345
# dt['name']='monis'
# dt.pop('name')
# dt['adress']='srg'
# print(dt)

# dt={
#     'name':{'fn':'abrar','lt':'iqbal'},
#     'pincode':{'address':'srg','city':'kashmir'}
# }
# del dt['name']
# print(dt)
# a=10
# b=20
# a=int(input('enter number 1:'))
# b=int(input('enter number 2:'))
# if (a>10 and b>20):
#     print('elibile')
# else:
#     print('n e')    
# a=10
# b=20
# a=int(input('enter number 1:'))
# b=int(input('enter number 2:'))
# if (a>10 or b>20):
#     print('elibile')
# else:
#     print('n e')   


try:
    n1=float(input('Enter first number:'))
    n2=float(input('Enter second number:'))
    print('choose operation,+,-,/,*')
    op = input('enter operation')
    if (op=='+'):
        print(n1 + n2)
    elif(op=='-'):
        print(n1-n2)
    elif(op=='/'):
        print(n1/n2)   
    elif(op=='*'):
        print(n1*n2)   
    else:
        print('invalid operator')              
except ZeroDivisionError:
    print('cant divide by zero')