#Задача 1:Напиши програма која ќе генерира листа од 10 случајни цели броеви помеѓу 1 и 100 
# и ќе ја испечати.
import numpy as np 
import math as m
import random as r
list=[]
for _ in range(1,11):
    list.append(r.randint(1,100))
print(list)

#Задача 2:Од листата добиена во Задача 1, 
# направи нова листа која ќе ги содржи само парните броеви.
list_parni=[]
for i in range(1,len(list)):
    if list[i]%2==0:
        list_parni.append(list[i])
print(list_parni)

#Задача 3:Креирај листа [4, 9, 16, 25, 36, 49, 64]. Користи math.sqrt за да извадиш 
#квадратен корен од секој број и испечати ја новата листа со резултатите
list3=[4,9,16,25,36,49,64]
list_sqrt=[]
for i in range (1,7):
    list_sqrt.append(m.sqrt(list3[i]))
print(list_sqrt)

#Задача 4:Имаш листа со броеви lista = [3, 1, 4, 1, 5, 9].
# Додај елемент 2
# Копирај ја листата
# Отстрани еден елемент 1
# Сортирај ја во опаѓачки редослед
# Прошири ја со [6, 5]
# Испечати ја оригиналната листа и копијата.
lista4 = [3,1,4,1,5,9]
lista4.append(2)
lista4.copy()
lista4.remove(3)
lista4.sort(reverse=True)
lista4.append(6)
lista4.append(5)
print(lista4)
# listac=lista4.copy()
# print(listac)

#Задача 5:Напиши програма која ќе избере случаен број од 1 до 20.
# Корисникот треба да погодува број (со input()). 
# По секој обид, програмата треба да каже дали бројот е поголем, помал или точно. 
# Ако корисникот не го погоди бројот во 6 обиди, програмата завршува и го прикажува точниот број.
x=r.randint(1,20)
while True:
    y=int(input("Vnesete broj\t "))
    if y>x:
        print("Vneseniot broj e pogolem od baraniot ")
    elif y<x:
        print("Vneseniot broj e pogolem od baraniot ")
    else:
        print(f"Cestito go pogodivte brojot {x} ")
        break
print("Kraj na igrata")

    
