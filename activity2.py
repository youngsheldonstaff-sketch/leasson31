from abc import ABC,abstractmethod

#
class animal(ABC):
    def move(self):
        pass


class human(animal):
    def move(self):
        print("i can walk or run")


class snake(animal):
    def move(self):
        print("i can crawl")


class dog(animal):
    def move(self):
        print("i can bark")

class lion(animal):
    def move(self):
        print("i can roar")

lions = lion()
d = dog()
h = human()
snakes = snake()

lions.move()
d.move()
h.move()
snakes.move()
