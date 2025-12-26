class Calculator:
    def add(self,a: int , b: int, c: int= 0):
        return a + b + c

calc = Calculator()
print(calc.add(5,2))
print(calc.add(3,4,5))
