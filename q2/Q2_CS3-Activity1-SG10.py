class Animal:

    def __init__(self, name: str):
        self.__name = name

    @property
    def name(self) -> str:
        return self.__name

    def eat(self) -> str:
        return f"{self.__name} eats food."

    def make_sound(self) -> str:
        return f"{self.__name} makes a sound."


class Lion(Animal):

    def make_sound(self) -> str:
        return f"{self.name} roars loudly!"

    def eat(self) -> str:
        return f"{self.name} eats fresh meat."


class Elephant(Animal):

    def make_sound(self) -> str:
        return f"{self.name} trumpets!"

    def eat(self) -> str:
        return f"{self.name} eats grass and fruits."


class Monkey(Animal):

    def make_sound(self) -> str:
        return f"{self.name} chatters!"

    def eat(self) -> str:
        return f"{self.name} eats bananas."


if __name__ == "__main__":
    animals = [
        Lion("Simba"),
        Elephant("Dumbo"),
        Monkey("George"),
    ]

    for animal in animals:
        print(animal.make_sound())
        print(animal.eat())
        print("-----")