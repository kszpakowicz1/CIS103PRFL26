

from datetime import *

#initial formulas:
def disform(m):
    k = m * 1.609344
    return (m, k)

def tempform(f):
    c = (f - 32) * (5/9)
    return (f, c)

def weiform(lb):
    kg = lb * 0.45359237
    return (lb, kg)


#formulas with user input and printed results:
def mitokm():
    x = float(input('Enter Miles: '))
    disform(x)
    (m , k) = disform(x)
    print('Miles: ', m, ' ', 'Kilometers: ', k)
    return

def fahtocel():
    x = float(input('Enter Fahrenheit: '))
    tempform(x)
    (f , c) = tempform(x)
    print('Fahrenheit: ', f, ' ', 'Celsius: ', c)
    return

def lbtokg():
    x = float(input('Enter Pounds: '))
    weiform(x)
    (lb , kg) = weiform(x)
    print('Pounds: ', lb, ' ', 'Kilograms: ', kg)
    return


#main function:
def P07():
     
    ans = 'y'
    while (ans.upper() == 'Y'):

        print('\n')
        print('------------------')
        print('Conversion Program')
        print('------------------')
        print('\n')
        print('---------------')
        mitokm()
        print('---------------')
        fahtocel()
        print('---------------')
        lbtokg()
        print('---------------')
        print('\n')
        
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P07 started at: ',
      datetime.now())

P07()

print('Program P07 ended at: ',
      datetime.now())


