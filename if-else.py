#  #if - else --> tarmoqlanish operatori
# age = int(input("Yoshingizni kiriting:"))
# if age > 18:
#    print("Kirish huquqiga egasiz")
# else:
#    print("Siz hali yoshsiz")
#    ball = int(input("Balingizni kiriting:"))
#    if ball < 56:
#       print("Siz imtihondan o'ta olmadingiz")
#    else:
#       print("Siz imtihondan o'ta oldingiz")

#       # Amaliyot
#       age = int(input("Yoshingizni kiriting;"))
#       if age >18 :
#       print("Siz pasport olish huquqiga egasiz;")  
#      else:
#    print("Siz pasport olish huquqiga ega emasssiz;")

# son = int(input("Son kiriting"))
# if son % 2 == 0:
#     print('Toq son')
# else:
#     print("Juft son")


# Amaliyot
# son = int(input("Sonni kiriting"))
# if son % 2 == 0 and son % 3 == 0:
#    print("6 ga bo'linadi")
# else:
#    print("6 ga bo'linmaydi")

# a = int("1-sonni kiriting")
# b = int("2-sonni kiriting")
# c = int("3-sonni kiriting")
# if a < b and b < c: 
#   print("YES")
# else:
#   print("NO")
# 36 mashq
#  a =(input("1-sonni kiriting"))
# b =(input("2-sonni kiriting"))
# if a < b:
#     print(a)
# else:
#     print(a,b)
# 37mashq
# a =(input("1-sonni kiriting"))
# b =(input("2-sonni kiriting"))
# if a <= b:
#    a = 0
#    print(a,b)
# else:
#  print(a,b)

# 35 mashq
# import math
# a = (input("1-sonni kiriting"))
# b = (input("2-sonni kiriting"))
# c = (input("3-sonni kiriting"))
# if a >= b >=c:
#     print(a * 2, b * 2, c * 2)
# else:
#     print(math.fabs(a),math.fabs(b),math.fabs(c))

# 36 mashq
# x = int(input("1-sonni kiriting: "))
# y = int(input("2-sonni kiriting: "))
# if x > y:
#     x = 2 * (x * y)
#     y = (x + y) / 2
#     print(x, y)
# else:
#     x = (x + y) / 2
#     y = 2 * (x * y)
#     print(x, y)
 
# import math
# a = int(input("1-sonni kiriting:")) 
# b = int(input("2-sonni kiriting:")) 
# c = int(input("3-sonni kiriting:")) 
# d = b ** 2 - 4 * a * c
# if d < 0:
#     print("NO")
# else:
#     x1 = (-b + math.sqrt(d)) / (2 * a)
#     x2 = (-b - math.sqrt(d) / (2 * a))
#     print(f"{x1:.2f}" , f"{x2:.2f}")


# #38-topshiriq
# x = float(input("1-sonni kiriting: "))
# y = float(input("2-sonni kiriting: "))
# z = float(input("3-sonni kiriting: "))
# if 1 <= x <= 3:
#     print(x)
# if 1 <= y <= 3:
#     print(y)
# if 1 <= z <= 3:
#     print(z)

#40-topshiriq
# x = int(input("1-sonni kiriting: "))
# y = int(input("2-sonni kiriting: "))
# z = int(input("3-sonni kiriting: "))
# if x > 0:
#     x = x ** 2
# if y > 0:
#     y = y ** 2
# if z > 0:
#     z = z ** 2
# print(x,y,z)



# x = float(input("1-sonni kiriting:"))
# y = float(input("2-sonni kiriting:"))
# a = (x + y) / 2
# b = 2 * x * y
# if x < y:
#     x = a
#     y = b
# elif x > y:
#     x = a
#     y = b
# else:
#     x = x 
#     y = y
# print(int(x) , int(y))


x = float(input("1-sonni kiriting: "))
y = float(input("2-sonni kiriting: "))
z = float(input("3-sonni kiriting: "))
min_value = min(x,y,z)
if x < 1 and y < 1 and z < 1:
      if min_value == x:
         x = (y + z) / 2
      elif min_value == y:
         y = (x + z) / 2 
      else:
         z = (x + y) / 2 
 print(x,y,z)     
