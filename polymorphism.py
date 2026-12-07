class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Move!")

class Car(Vehicle):
  pass

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang") #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747") #Create a Plane object

for x in (car1, boat1, plane1):
  print(x.brand)
  print(x.model)
  x.move()



# Inside the editor, complete the following steps:
# Create a class Cat with a method sound that prints "Meow"
# Create a class Fox with a method sound that prints "Wa-pa-pa-pa-pa-pow!"
# Create objects c1 = Cat() and f1 = Fox()
# Call sound() on both objects


#   # Create the Cat class

# class Cat:
#   def sound(self):
#     print("Meow")

# # Create the Fox class
# class Fox:
#   def sound(self):
#     print("Wa-pa-pa-pa-pa-pow!")

# # Create objects and loop
# c1 = Cat() 
# f1 = Fox()

# for x in (c1, f1):
#   x.sound()