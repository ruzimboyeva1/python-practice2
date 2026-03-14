# Python operators
# 1. Arithmetic operators( + - * / % ** //)
x = 8
y = 2
# modules(%) - qoldiqni hisoblash
print( x % y)
print( 3 % 8)
print( 4 // 2, 12 // 5)

# comparison(solishtirish) operators => Boolean values(trur,false)
# ==
print( 3 == 4) #False
print( 5.5 == 5.50) #True
print( 8.5 == 8) # False

# !=
print(3 != 4) #true
print(5 != 8) #false
print(8 != 8) #false

#  >
print(x > y)
print(x < y)

# >=
print(5 >= 3, 5 >= 5 )
print(5 <= 3, 8.2 <= 8.20)

# Logical(Mantiqiy) operators
# and operator
score = 86
print(score > 69 and score < 86)
print(8 == 8 and 8 < 7)

# or operators
print(8 == 8 or 8 < 7)
print(score > 69 or score > 86)

# not (True => False)
print(not(12 > 18))
print(not(8 == 8 or 8 < 7))