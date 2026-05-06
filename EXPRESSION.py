class expression():

    def __init__(self, num1, num2, op):
        self.op = op
        self.num1 = num1
        self.num2 = num2 

    def add(self):
        return self.num1 + self.num2
    
    def sub(self):
        return self.num1 - self.num2
    
    def div(self):
        return self.num1 / self.num2
    
    def mul(self):
        return self.num1 * self.num2
    

print("Welcome!")

a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
c = input("Enter the operation you wish to perform (+, -, / or *): ")
ob = expression(a, b, c)

print("Your expression: ", a, c, b, end = " = ")

if c == "+":
    print(ob.add())
elif c == "-":
    print(ob.sub())
elif c == "/":
    print(ob.div())
elif c == "*":
    print(ob.mul())
else:
    print("Enter valid operation (+, -, / or *).")