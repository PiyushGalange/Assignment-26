# Write a Python program to implement a class named Demo with the following specifications :
# * The class should contain 2 instance variables No1 and No2 
# * The class should contain one class variable named value.
# * Define a contructor (__init__) that accepts 2 parameters and initializes the instance variables.
# * Implement two instance methods :
#       1. Fun() - displays the values of instances variable No1 and No2
#       2. Gun() - displays the values of instances variable No1 and No2   
# Create 2 objects of the demo class as follows:
# obj1 = Demo(11, 21)
# obj2 = Demo(51, 101)
# Call the instance method in the given sequence
# obj1.Fun()
# obj2.Fun()
# obj1.Gun()
# obj2.Gun()

class Demo:

    Value = 100   # Class Variable

    def __init__(self, A, B):
        self.No1 = A        #instance varaiable
        self.No2 = B        #instance varaiable


    def Fun(self):
        print()
        print("Inside Fun")
        print("No1", self.No1)
        print("No2", self.No2)

    def Gun(self):
        print()
        print("Inside Gun")
        print("No1", self.No1)
        print("No2", self.No2)



def main():

    obj1 = Demo(11, 21)
    obj2 = Demo(51, 101)

    obj1.Fun()
    obj2.Fun()
    obj1.Gun()
    obj2.Gun()



if __name__ == "__main__":
    main()


'''Output


C:\Users\SONY\Desktop\Self Study\Python self study\Assignment 26>python ClassDemoassignment26.py

Inside Fun
No1 11
No2 21

Inside Fun
No1 51
No2 101

Inside Gun
No1 11
No2 21

Inside Gun
No1 51
No2 101

C:\Users\SONY\Desktop\Self Study\Python self study\Assignment 26>
'''