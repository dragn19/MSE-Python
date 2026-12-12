class Person:
    def __init__(self, name, address, age):
        self.__name = name
        self.address = address
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self, value):
        if value == "":
            raise Exception("Your name can't be empty.")
        else:
            self.__name = value
    def greet(self):
        print("Greetings from the person " + self.__name)

person1 = Person("Alice", "123 Main St", 30)
person1.greet()
person1.name = "Christine"
person1.greet()