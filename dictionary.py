otam = {'ismi':'Dilmurod', 'yil':1984,'viloyat':'Xorazm'}
yil = otam['yil']
viloyat = otam['viloyat']
print(f"Otamning ismi {otam['ismi']}, {yil}-yilda, {viloyat} viloyatida tug'ilgan")
onam = {'ismi':'Dilnoza', 'dyil':1985,'viloyat':'Xorazm'}
dyil = onam['dyil']
viloyat = onam['viloyat']
print(f"Onamning ismi {onam['ismi']}, {dyil}-yilda, {viloyat} viloyatida tug'ilgan")
singlimm = {'ismi':'Muhlisa', 'myil':2013,'viloyat':'Xorazm'}
myil = singlimm['myil']
viloyat = singlimm['viloyat']
print(f"1-singlimning ismi {singlimm['ismi']}, {myil}-yilda, {viloyat} viloyatida tug'ilgan")
singlim2 = {'ismi':'Shahrizoda', 'shyil':2016,'viloyat':'Xorazm'}
shyil = singlim2['shyil']
viloyat = singlim2['viloyat']
print(f"2-singlimning ismi {singlim2['ismi']}, {shyil}-yilda, {viloyat} viloyatida tug'ilgan")
singlim3 = {'ismi':'Zuhra', 'zyil':2018,'viloyat':'Xorazm'}
zyil = singlim3['zyil']
viloyat = singlim3['viloyat']
print(f"3-singlimning ismi {singlim3['ismi']}, {myil}-yilda, {viloyat} viloyatida tug'ilgan")
ukam = {'ismi':'Muhammadtohir', 'tyil':2024,'viloyat':'Xorazm'}
tyil = ukam['tyil']
viloyat = ukam['viloyat']
print(f"1-singlimning ismi {ukam['ismi']}, {tyil}-yilda, {viloyat} viloyatida tug'ilgan")
#Amaliyot-2
taomlar = {
    'Otam':'manti',
    'Onam':'shashlik',
    'Muxlisa':"lag'mon",
    'Shahrizoda':"mastava",
    'Zuhra':"somsa",
    'Muhammadtohir':"osh"
    }

taom = taomlar['Otam']
taom1 = taomlar['Onam']
taom2 = taomlar['Muxlisa']
taom3 = taomlar['Shahrizoda']
taom4 = taomlar['Zuhra']
taom5 = taomlar['Muhammadtohir']
print(f"Otamning sevimli taomi {taom}. Onamning sevimli taomi {taom1} . Muxlisaning sevimli taomi {taom2}. Shahrizodaningning sevimli taomi {taom3}. Zuhraning sevimli taomi {taom4} . Muhammadtohirning sevimli taomi {taom5} . ")

#Amaliyot-3
izohli_lugat = {
   'string':"Matn",
    'float':"O'nlik son",
    'integer':"Butun son",
    'list':"Ro'yxat",
    'tuple':"O'zgarmas ro'yxat",
    'ignore': "E'tiborsiz qoldirmoq",
    'if': "Agar",
    'else' : "Boshqa"}
#Amaliyot-4
kalit = input("Kalit so'z kiriting:").lower()
print(izohli_lugat.get(kalit,"Bunday so'z mavjud emas ekan"))

kalit = input("Kalit so'z kiriting qani:").lower()
tarjima = izohli_lugat.get(kalit)
if tarjima==None:
    print("Bunday so'z mavjud emas ekan")
else:
    print(f"{kalit.title()} so'zi {tarjima} deb tarjima qilinadi")