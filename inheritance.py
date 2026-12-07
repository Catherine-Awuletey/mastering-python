# Inside the editor, complete the following steps:
# Create a parent class Animal with an __init__ that takes name
# Add a method speak that prints the name
# Create a child class Dog that inherits from Animal
# Create an object d1 = Dog("Rex")
# Call d1.speak()

# Create the Animal class
class Animal:
  def __init__(self, name):
    self.name = name
    

  def speak(self):
    print(self.name)

# Create the Dog class (inherits from Animal)
class Dog(Animal):
   pass

# Create an object

d1 = Dog("Rex")


# Call the speak method

d1.speak()