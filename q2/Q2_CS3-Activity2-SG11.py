# 1. Answer the following questions:
#   a. What is duck typing as explained in the video?
#           Duck typing is a style of dynamic typing where an object's suitability
#           is determined by the methods and attributes it has (its behavior/interface)
#           rather than its explicit class or inheritance hierarchy,
#           "if it walks like a duck and quacks like a duck, it's a duck."
#
#   b. What did the Car class need to have so it could work inside the same loop as Dog and Cat,
#      even if it does not inherit from the Animal class?
#           It needed to define the same method name and compatible signature that the loop calls on Dog and Cat
#           (for example, speak() or make_sound()). Because Python resolves method calls by name at runtime 
#           rather than requiring a shared parent class, having that matching method is enough.

#2. Create the python code:

class Car:

    def move(self):
        print("The car drives on the road.")


class Boat:

    def move(self):
        print("The boat sails on water.")


class Drone:

    def move(self):
        print("The drone flies in the sky.")


def start_trip(vehicle):
    vehicle.move()


if __name__ == "__main__":
    car = Car()
    boat = Boat()
    drone = Drone()

    start_trip(car)
    start_trip(boat)
    start_trip(drone)