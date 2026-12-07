from abc import ABC, abstractmethod

class animal(ABC):
    @abstractmethod
    def move(self):
        pass
class human(animal):
    def move(self):
        print("I can walk and run")
class snake(animal):
    def move(self):
        print("I can slither")
class dog(animal):
    def move(self):
        print("I can bark")
class lion(animal):
    def move(self):
        print("I can roar")

humans = human()
snakes = snake()
dogs = dog()
lions = lion()
humans.move()
snakes.move()
dogs.move()
lions.move()


