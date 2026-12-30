# 1. Define the class (the blueprint)
class Dog:
    # Initializer method to set up attributes
    def __init__(self, name, breed):
        self.name = name    # Attribute
        self.breed = breed  # Attribute

    # Method (an action the object can perform)
    def bark(self):
        return f"{self.name} says woof!"

# 2. Create objects (instances) from the class
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")

# 3. Access attributes and call methods
print(dog1.name)    # Output: Buddy
print(dog2.breed)  # Output: Max says woof!
