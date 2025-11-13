print ("Enter your name: 1 penambahan, 2 pengurangan, 3 perkalian, 4 pembagian")
#print(("Hello {name)")
menu = input ()
print ("Enter var 1:")
angka1 = input()
print("Enter var 2:")
angka2 = input()

if menu == 1:
#penambahan 
   print("penambahan")
   x = float(angka1) + float(angka2) 
   print (x)
elif menu == 2:
#pengurangan
     print ("pengurangan")
     x= float (angka1) - float (angka2)
     print (x)
elif menu == 3:
#perkalian
     print ("perkalian")
     x = float (angka1)* float (angka2)
     print(x)
else:
#pembagian
     print ("pembagian")
     x = float (angka1) / float (angka2)
     print(x)