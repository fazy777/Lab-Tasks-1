# First Finding The Quderents
import math
x1 = int(input("Input X1 :"))
x2 = int(input("Input X2 :"))
y1 = int(input("Input Y1 :"))
y2 = int(input("Input Y2 :"))
if x1<0 and y1>0:
    q1 = "2nd Quaderent"
elif x1>0 and y1<0:
    q1 = "4th Quaderent"
elif x1>0 and y1>0:
    q1 = "1st Quaderent"
elif x1<0 and y1<0:
    q1 = "3rd Quaderent"
elif x1==0 and y1==0:
    q1 = "Origin"
elif x1==0 and (y1<0 or y1>0):
    q1 = "Its A Horizontal Line"
elif y1==0 and (x1<0 or x1>0):
    q1 = "Its A Vertical Line"
else:
    q1 ="Its Not On The Quaderents"

print(f"The X1 and Y1 Lies In The {q1}")


if x2<0 and y2>0:
    q2 = "2nd Quaderent"
elif x2>0 and y2<0:
    q2 = "4th Quaderent"
elif x2>0 and y2>0:
    q2 = "1st Quaderent"
elif x2<0 and y2<0:
    q2 = "3rd Quaderent"
elif x2==0 and y2==0:
    q2 = "Origin"
elif x2==0 and (y2<0 or y2>0):
    q2 = "Its A Horizontal Line"
elif y2==0 and (x2<0 or x2>0):
    q2 = "Its A Vertical Line"
else:
    q2 ="Its Not On The Quaderents"
      
print(f"The X2 and Y2 Lies In The {q2}")

# Distance
formula_01 = (x2-x1)**2
formula_02 = (y2-y1)**2
formula_03 = formula_01 + formula_02
Distance = math.sqrt(formula_03)
print(f"The Distance Between X1 and Y1 Or X2 and Y2 Is The :{Distance :.2f}")

