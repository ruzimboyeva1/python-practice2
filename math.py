
# Python math Module
import math
# constants
print(math.e) # 2.71
print(math.pi) # 3.14

# methods
print(math.fabs(-5))
print(math.fabs(8))

square_root = math.sqrt(25)
print(square_root)

print(math.pow(2, 5))
print(math.pow(11, 3))

# n! = 1 * 2 * 3 ... (n - 1) * n
print(math.factorial(5))

# up(yuqoriga) rounding
print(math.ceil(4.3)) # 5
print(math.ceil(4.7)) # 5

# down(pastga) rounding
print(math.floor(4.7)) # 4
print(math.floor(4.3)) # 4

# sin/cos/tg/ctg
print(math.sin(math.radians(90)))
print(math.cos(math.radians(30)))
print(math.tan(math.radians(45)))
print(math.sin(1.2))

print(math.exp(2))

# Amaliyot
x = int(input("Istalgan son kiriting: ")) # 23 => "23" => 23
xabar1 = f"{x} ning kvadrati {x ** 2} ga teng"
xabar2 = f"{x} ning kubi {x ** 3} ga teng"
print(xabar1)
print(xabar2)

xabar1 =str(x) + " ning kvadrati " + str(x ** 2) + " ga teng"
xabar2 =str(x) + " ning kubi " + str(x ** 3) + " ga teng"
print(xabar1)
print(xabar2)

yosh = int(input("Yoshingizni kiriting: "))
t_yil = 2025 - yosh
print("Siz " + str(t_yil) + " yilda tug'ilgansiz")

a=int(input("Birinchi soni kiriting: "))
b=int(input("Ikinchi soni kiriting: "))
print(f"{a}+{b}=",a+b)
print(f"{a}-{b}=",a-b)
