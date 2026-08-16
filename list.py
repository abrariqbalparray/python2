# #list intialization
# list=['abrar','monis',12,12.5,True]
# print(list)
# #list printing using index
# print(list[2])

# #update the list
# list[2]='tafeem'
# print(list)

# #input function
# a=input("enter your namr:")
# print(a)

# #example of lst and slicing
# list=['abrar','ahmad',12,12.5,True]
# print(list[2])
# print(list[1:4])#slicing
# print(list[:7])#blank slicing
# print(list[1:])


# list=['abrar','monis','ahsan',12,12.5]
# print(len(list))# lenght of list
# print(type(list))# type of datatype


# a='abrar'
# print(a[2])
# b="monis"
# print(b.upper())#used to small to capital
# c="MONIS"
# print(c.lower())#capital to small

# list = ['abrar','monis',12,12.5,13]
# list[1]='ahsan'#update
# list.append('wasiq')#add without index number
# list.insert(1,90)#add in list withy index
# list.remove('abrar')#remove item by value
# list.pop(0)#remove by index
# print(list)

# #tuple
# tuple =('abrar',12,12.5,'monis')#it is immutable rest is same as list
# print(tuple)#any operation cant be performed

#set is collection of items stored in single varible ,mutable,not indexed
# set = {'abrar','monis',12,12.5,13}
# set.add("ahsan")
# set.remove('abrar')
# print(set)

#dictionary is oedered and indexing accessed through keys,data is stored in key value pairs,
# no duplicate in keys but duplicate is allowed in value but takes single value
# dict={'name':'abrar',
#      'rollno':13,
#      'pincode':190001,
#      }
# dict['pincode']=190002 #update
# dict.pop('name')#remove
# dict['address']='srg'#add
# print(dict)
# #nested list
# lt = [['abrar',12,34,57,89,12,'monis'],['umer','ahsan',30,50,32]]
# lt[0][6]='ahsan'#update
# lt.append('tafeem')#add with value
# lt[0].insert(3,'sahil')#add by index
# del lt[0][0]
# print(lt[0][1])#0 as main index and 2 as sub index ,,we have two lists inside a single list first index 0 then sub index and after that inidex 1 and sub index
# print(lt)


# list = [[['abrar',12,12.5],['monis',14,14.5]],[['tafeem',13,13.5],['sahil',16,16.5]],[['ubaid',15,15.5],['basit',17,17.5]]]#inside one list there are two lists
# print(list[0][0][0])
# print(list[1][1][1])
# print(list[2][0][2])
# list[1][0][0]='ahsan'
# list[1][1].insert(2,'khan')
# del list[0][0][0]
# print(list)
list = [[[['abrar',12,12.5],['tafeem',134,13.5]],[['sahil',14,14.5],['ubaid',15,15.5]]],[[['basit',17,17.5],['monis',18,18.5]],[['tufail',19,19.5],['ahmad',20,20.5]]],[[['mohsin',21,21.5],['musaib',22,22.5]]]]
print(list[0][0][0][0])
print(list[1][0][1][2])
list[0][0][0][0]='hafiz'
list[1][1][1].insert(2,'abdul')
del list[1][1][1][1]
print(list)