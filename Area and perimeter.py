class A: #A means Area
    def __init__(self, radius):
        self.radius = radius

    def display_info(self):
        print("The area of the circle is {}".format(3.14 * (self.radius ** 2)))
    
class P: #P means perimeter
    def __init__(self, radius):
        self.radius = radius

    def display_info(self):
        print("The area of the circle is {}".format(2 * 3.14 * self.radius))

ask = int(input("Choose a number from\n1. Area calculator\n2. Perimeter calculator:- "))

if ask == 1:
    x = int(input("Enter radius of circle:- "))
    A(x)
elif ask == 2:
    x = int(input("Enter radius of circle:- "))
    P(x)
else:
    print("Invalid input please enter a valid input.")