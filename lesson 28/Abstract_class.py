from abc import ABC ,abstractmethod
class absclass(ABC):
    def print(self,x):
        print(x)

    @abstractmethod
    def task(self):
        pass

class test_class(absclass):
    def task(self,g):
        print(g)

test_obj =test_class()
test_obj.task("Hello ,how are you?")
    
        
