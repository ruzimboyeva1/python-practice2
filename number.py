#  Ma'lumot turlari (Data types)
# 1. String(matn)
# 2. Number(son) => 1. Integer(butun son) 5 -5 10; 2. Float(o'nlik son) 5.78 -8.99 0.75
# 3. Boolean(mantiqiy qiymat)  => 1.True(Haqiqat); 2.False(Yolg'on).
text ="Lerem ipsum"
age = 16
is_student = True
# Type => ma'lumotni typini yani tip teshkiradi
print(type(text))  #string
print(type(-78))   #int
print(type(8.97))  #float
print(type(is_student)) #bool

a = 20 
b = -30
c = a * b
print(c)  #10

pi =3.1415
radius = 10
diametr = 2 * radius
yuza = pi * radius ** 2
print(diametr)
print(yuza)
print(50/10)

a = 2
b = 3.0
# Quyidagi arifmetik amallarning natijasi o'nlik son hosil qiladi
print(a+b) 
print(a*b)
print(a**b)
print(2*(a+b))


aholi_soni = 7_594_000_000 # o'zmizga qulay bo'lishi uchun shinday yozdik
print("Yer kurrasida", aholi_soni, " ga yaqin odam yashaydi")

PI = 3.1415
raduis = 9.81

# x =7
# y = -5
# z = 10
x,y,z = 7, -5 , 10
print(x + y - z)

kv_tomon = input("Kvadrat tomonini kiriting:  ") # 5 => "5"; 
print(type(kv_tomon))
# INT ()
x = int(kv_tomon)
print(x ** 2)

# typecasting - bir  turdagi ma'lumotni boshqa turga o'zgartirish
ism = 'Jobir'
yosh = 36
# Jobir 36 yoshda
xabar = ism + ' ' + str(yosh) + ' yoshda'
print(xabar)

print(int(5.36)) #5
print(int(5.5)) #5
print(float('8.87')) # 8.87 =>
print(float(5))  # 5.0