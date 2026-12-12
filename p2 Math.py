#calculate the area of a: rectangle, triangle, and circle
#use formulas, input, print

#Arect = w * h
#Atri = 0.5 * b * h
#Acirc = math.pi * (r^2)

import math

print('\n')
print('------------------------------------------------------------------')
print("This program will let you find the area of three different shapes.")
print('------------------------------------------------------------------')
print('\n')
input('Hit the enter key to continue ')



print('\n'*2)

print(' Rectangle')
w = int(input('Type in the width: '))
hr = int(input('Type in the height: '))

Arect = w * hr

print('The area of the rectangle is ', Arect)
input(' ')



print(' Triangle')
b = int(input('Type in the base: '))
ht = int(input('Type in the height: '))

Atri = (0.5 * b) * ht

print('The area of the triangle is ', Atri)
input(' ')



print(' Circle')
r = int(input('Type in the radius: '))

Acirc = math.pi * (r*r)

print('The area of the circle is ', Acirc)
input(' ')



