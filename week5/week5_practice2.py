class Person:
    def __init__(self, name, address, age):
        self.__name = name
        self.address = address
        self. age = age
    def describe(self):
        return"Person({}, {})".format(self.__name, self.age)
    def greet(self):
        print("Greetings from the person " + self.__name)
    def get_name(self):
        return self.__name
person1 = Person("Alice", "123 Main St", 30)
print(person1.describe())