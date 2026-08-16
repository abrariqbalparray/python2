dt={"1":{'name':'abrar','pincode':19001,'adress':'budgam'},
    "2":{'name':'monis','pincode':19002,'adress':'kulgam'},
    "3":{'name':'tufail','pincode':19003,'adress':'srinagar'},
    "4":{'name':'sahil','pincode':19004,'adress':'pulwama'}}
dt['1']['pincode']=190006#update
dt['5']={'name':'basit','pincode':19007,'adress':'jammu'}#add another dictionary
del dt['5']['pincode']#remove dic. by value or whole dictionary
 
print(dt)

#nested of  nestes dictionary

dt={'1':{'name':{'firstname':'abrar','lastname':'iqbal'},'adress':{'pincode':19000,'city':'ompora'},'country':{'state':'kashmir','district':'budgam'}},
    '2':{'name':{'firstname':'monis','lastname':'farooq'},'adress':{'pincode':19001,'city':'harwan'},'country':{'state':'kashmir','district':'srinagar'}},
    '3':{'name':{'firstname':'tufail','lastname':'bhat'},'adress':{'pincode':19002,'city':'matan'},'country':{'state':'kashmir','district':'pulwama'}}
}
dt['1']['name']['firstname']='dar'#update
dt['4']={'name':{'firstname':'sahil','lastname':'khan'},'adress':{'pincode':19003,'city':'nowgam'},'country':{'state':'kashmir','district':'kulgam'}}#add
del dt['2']
print(dt['4544'])