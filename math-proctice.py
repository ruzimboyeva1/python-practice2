# 1
import math
x = float (input("1-sonni kiriting: "))# 5.35 => "5.35"
y = float (input("2-sonni kiriting:"))
a = x + y
b = math.pow (y,2)
c = b + 2
d = x + math.pow(x,3) / 5
e = math.exp(y + 2)
c1 = a / (b + math.fabs(c /d)) + e
print("%.1f" % c1)
#2
import math
a = float(input('1- sonnin kiriting:'))
b =  float(input("2- sonni kiriting :"))
c = math.pow(a,2) + math.pow(b,2) + 2
d = b * (a + b) / (2 * b + a * b)
t = math.pow(a, 1 / 5) + math.pow(d, 1 / 4) * c
print(("%.2f" % t))


# Amaliyot
import math
a = int(input("1-sonni kiriting:"))
b = int(input("2-sonni kiriting:"))
c = int(input("3-sonni kiriting:"))
x = float(input("4-sonni kiriting:"))
y = 8.2 * math.pow(x, 2)
z = math.fabs(x ** 3 + 3 * x)
k = math.cos(x -2)
m = math.sqrt(z + k)
t = a / 4 + b / 3 + c / 2 + 1
w1 = 0.75  + (y + m) /t
print("%.2f" % w1)

# Amaliyot2
import math
a = int(input("1-sonni kiriting:"))
b = int(input("2-sonni kiriting:"))
c = int(input("3-sonni kiriting:"))
d = int(input("4-sonni kiriting:"))
x = float(input("5-sonni kiriting:"))
y1 = (a*x*x + b*x + c) / (x*x*x + a*a*x + a*a)
y2 = math.cos((a*x + b) / (c*x + d + 2))
y = y1 + y2

print(f"{y:.2f}")

# masala29
import math
a = int(input("1-sonni kiriting;"))
x = float(input("2-sonni kiriting;"))
y = float(input("3-sonni kiriting;"))
b = math.pow(y,2) + math.exp(x)
c = math.sqrt(math.cos(x) + a / math.pow (x,2) + 2) 
d = math