class Dog:
    animal = "Dog"   # class variable

    def __init__(self, breed, colour):   # constructor
        self.breed = breed
        self.colour = colour


# creating two objects
dog1 = Dog("Labrador", "Black")
dog2 = Dog("German Shepherd", "Brown")

# displaying details
print("Dog 1 Details")
print("Animal:", Dog.animal)
print("Breed:", dog1.breed)
print("Colour:", dog1.colour)

print("\nDog 2 Details")
print("Animal:", Dog.animal)
print("Breed:", dog2.breed)
print("Colour:", dog2.colour)