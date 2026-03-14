#  String - matn
# Data types(Ma'lumot turlari) : 1.string(matn) 2.number(son) 3.Boolean( Mantiqiy)
region =  "Xorazm"
city = "Shovot"
street = "Go'zal"
emoji = "🧑‍💻"
firstname = "Maftuna"
lastname = "Rajabboyeva"

# Matnlarni qo'shish(birlashtirish)
# " Men Xorazm  viloyati Shovot tumanida yashayman"
address =" Men " + region + "viloyat " + city + " tumanida yashayman"
text = "Mening ismim " +  "fistname"
full_name = "Mening to'liq ism familyam "  +  "fistname" + " " + lastname
print(full_name)
print(address)
print(text)

# f-string
name = f"Meing  to'liq ism familyam {firstname} {lastname}"
full_address = f"Men {region} viloyat {city} tumanida yashayman"
print(full_address)

kocha ="Bog'bon"
mahalla ="Sog'bon"
tuman = "Bodomzor"
viloyat ="Samarqand"
full_address =f"{kocha} ko'chasi {mahalla} mahallasi {tuman} tumani {viloyat} viloyati"
print(full_address)

full_address= kocha + "" + "kochasi" + "" +"mahalla" +"" +"tuman"+ ""+"viloyat"
print(full_address)

# String metodlari
fistname = "John"
lastname = "Doe"
fullname = f"{fistname} {lastname}"
#  upper() / lower()
print(fullname.upper())  #JOHN DOE
print(fullname.lower())  #john doe
print("Maftunjon".upper())
# title() / capitalize()
print("Welcome to uzbekiston".title()) #Welcome To Uzbekiston
print("Where are you from?".title())
print("manual tester".capitalize())
fullname = fullname.capitalize() #John doe
print(fullname)

# Chap ongdagi joylarni olish
meva = "     olma     "
print("Men " + meva.lstrip() + " yaxshi ko'raman") #chapdagi joyni olod
print("Men " + meva.rstrip() + " yaxshi ko'raman") #ongdagi joyni olod
print("Men " + meva.strip() + " yaxshi ko'raman") #ikkisinam olod
print("Men " + meva + " yaxshi ko'raman")

# inpit()
nickname1 ="rajabboyeva1"
nickname2 =input()
print("1-account:" , nickname1)
print("Foydalanuvchi accaunti:" , nickname2)

# Amalyot
kocha = input("Iltimos, kochangizni kiriting")
mahalla = input("Iltimos, mahallangizni kiriting")
tuman = input("Iltimos, tumaningizni kiriting")
viloyat = input("Iltimos,  viloyatingizni kiriting")
print(f"{kocha} kochasi, \n {mahalla} mahallasi , \n {tuman} tumani , \n {viloyat} viloyati ,\n ")

