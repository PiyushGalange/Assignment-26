# Write a Python program to implement a class named Circle with the following requirements :
# * The class should contain 3 instance variables Radius, Area and Circumference 
# * The class should contain one class variable named PI, initialized to 3.14.
# * Define a contructor (__init__) that initialize all instance variables to 0.0.
# * Implement two instance methods :
#       1. Accept() - accept radius of circle from user
#       2. CalculateArea() - Calculate the area of circle and store it in the Area variable
#       3. CalculateCircumferencce() - Calculate the area of circle and store it in the circumference variable
#       4. Display() - Displays the value of Area, radius and circumference.
# Create multiple objects of the Circle class and invoke all the instance method for each object



class Circle : 
    PI = 3.14 

    def __init__(self):
        self.Radius = 0.0
        self.Area = 0.0
        self.Circumference = 0.0

    def Accept(self):
        self.Radius = float(input("Enter the radius : "))

    def CalculateArea(self):
        self.Area = self.PI * self.Radius * self.Radius

    def CalculateCircumference(self):
        self.Circumference = 2 * self.PI * self.Radius

    def Display(self):
        print("-"*50)
        print("Radius : ", self.Radius)
        print("Area : ", self.Area)
        print("Circumference :", self.Circumference) 


def main():

    obj1 = Circle()
    obj1.Accept()
    obj1.CalculateArea()
    obj1.CalculateCircumference()
    obj1.Display()

    obj2 = Circle()
    obj2.Accept()
    obj2.CalculateArea()
    obj2.CalculateCircumference()
    obj2.Display()
    

if __name__ == "__main__":
    main()



'''
Output


C:\Users\SONY\Desktop\Self Study\Python self study\Assignment 26>python classcircleassignment26.py
Enter the radius : 5
--------------------------------------------------
Radius :  5.0
Area :  78.5
Circumference : 31.400000000000002
Enter the radius :'''