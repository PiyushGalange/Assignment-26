# Write a Python program to implement a class name Arithmetic with the following charachteristics
# The class should contain two instance variable: Value1 and Value2
# Define a constructor (__init__) that initializes all instance variables at 0
# Implement the following instance methods:
# Accept() - accepts value for Value1 and Value2 from user
# Addition()- return the addition of Value1 and Value2
# Substraction() - returns the substraction of Value1 and Value2
# Multiplication() - returns the multiplication of Value1 and Value2
# Division()- returns the division of Value1 and Value2 (handle division by zero properly)
# Create multiple objects of the Arithmetice class and invoke all the instance methods.

class Arithmetic :

    def __init__(self):
        self.Value1 = 0.0
        self.Value2 = 0.0

    def Accept(self):
        self.Value1 = float(input("Enter --- Value1 --- : "))
        self.Value2 = float(input("Enter --- Value2 --- : "))

    def Addition(self):
        return self.Value1 + self.Value2


    def Substraction(self):
        return self.Value1 - self.Value2

    def Multiplication(self):
        return self.Value1 * self.Value2

    def Division(self):
        if self.Value2 == 0:
            return "Division by Zero is not possible."
        return self.Value1 / self.Value2

    
    def Display(self):
        print("-"*40)
        print(f"Value 1 :", self.Value1)
        print(f"Value 2 :", self.Value2)
        print(f"Addition of Numbers is {self.Addition()}")
        print(f"Substraction of Numbers is {self.Substraction()}")
        print(f"Multiplicate  of  Numbers is {self.Multiplication()}")
        print(f"Division of two numbers is {self.Division()}")
        print("-"*40)

def main():
    print("Enter details of Object 1 ")

    obj1 = Arithmetic()
    obj1.Accept()
    obj1.Display()

    print("\nEnter details of Object 2 ")
    
    obj2 = Arithmetic()
    obj2.Accept()
    obj2.Display()
    




if __name__ == "__main__":
    main()
    


