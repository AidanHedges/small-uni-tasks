class Animal:
    def make_sound(self):
        print("Some sound")


class Dog(Animal):
    def make_sound(self):
        print("Woof!")


class Cat(Animal):
    def make_sound(self):
        print("Meow!")


Dog().make_sound()
Cat().make_sound()
