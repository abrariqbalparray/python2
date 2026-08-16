#polymorphism
class dog:
    def speaks(self):
        print('dog barks')

class cat:
    def speaks(self):
        print('cat meow')        

d=dog()
c=cat()
d.speaks()
c.speaks()

#inheritence
class animal:
    def speaks(self):
        print('animal speaks')

class dog(animal):
    def barks(self):
        print('dog barks')  

d=dog()
d.speaks()        
d.barks()


#constructor

class cal():
    def __init__(self):
        print('i m from constructor')
        self.add(3,5)#we have to call first function throunh self
    def add(self,a,b):
        print(a+b)


a=cal()  
# a.add(2,4)  

