num1 = float(input('Enter first number:'))
num2 = float(input('Enter second number:'))
print('choose operation')
print('+ for addition ')
print('- for substraction ')
print('/ for divide ')
print('* for multiplication ')

op = input('enter operator:')

if op=='+':
    print('Result =',num1+num2)
elif op=='_':
    print('Result =',num1-num2)

elif op=='/':
    if num2 !=0:
        print('Result =',num1/num2)
    else:
        print('can not divided by zero')  

elif op=='*':
    print('Result=',num1*num2)  

else:
    ('invalidf operator')      

