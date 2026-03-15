from abc import ABC, abstractmethod 

# 
class absclass(ABC):
    def print(self,x):
        print(x)
    
    @abstractmethod
    def task(self):
        print("we are in side abstract method ")


class test(absclass):
    def task(self):
        print("we are in test class")


testobj = test()

testobj.task()

testobj.print(100)





    
       
