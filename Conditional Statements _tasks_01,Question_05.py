# First Discriminant
import math
a = int(input("Input A :"))
b = int(input("Input B :"))
c = int(input("Input C :"))
Discriminant = (b**2)-((4*a)*c)
if Discriminant==0:
    print("Roots are real, equal and rational")
elif Discriminant>0:
    print("Roots are real, distinct and irrational")
elif Discriminant<0:
    print("Roots are imaginary")
else:
    print("Discriminant Is False")

# Calculates the roots by using Quadratic Formula
if Discriminant<0 :
    Discriminant = abs(Discriminant)
    formula_01 = math.sqrt(Discriminant)
    x1 = ((-b)+(formula_01))/(2*a)
    x2 = ((-b)-(formula_01))/(2*a)
print(f"Your X1 Value Is \n:{x1 :.3f}\n And\n {x2 :.3f} ")






