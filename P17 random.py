from datetime import *
from random import *
import random

#Use: list, random, func, loops(for/while)

def powerbll():
    print('Power Ball:')
    pblist = []
    for x in range(1,6,1):
        num = random.randint(1,69)
        while num in pblist: #if numb is already in list, generates a new one
            num = random.randint(1,69)
            
        pblist.append(num)
    pblist.sort()
    print(pblist)
    return

def megamill():
    print('Mega Million:')
    mmlist = []
    for x in range(1,6,1):
        num = random.randint(1,70)
        while num in mmlist:
            num = random.randint(1,70)
            
        mmlist.append(num)
    mmlist.sort()
    print(mmlist)
    return

def luckyd():
    print('Lucky Day Lotto:')
    ldlist = []
    for x in range(1,6,1):
        num = random.randint(1,45)
        while num in ldlist:
            num = random.randint(1,45)
            
        ldlist.append(num)
    ldlist.sort()
    print(ldlist)
    return

def lotto():
    print('Lotto:')
    llist = []
    for x in range(1,7,1):
        num = random.randint(1,52)
        while num in llist:
            num = random.randint(1,52)
            
        llist.append(num)
    llist.sort()
    print(llist)
    return

def main():
    print('------------')
    print('Lottery Game')
    print('------------')
    
    print('1. Powerball')
    print('2. Mega Million')
    print('3. Lucky Day Lotto')
    print('4. Lotto')
    print('9. Quit')
    print('\n')
    select = (input('Pick a game by typing in the number(1-4): '))
    print('\n')
    if (select == '1'):
        powerbll()
    elif (select == '2'):
        megamill()
    elif (select == '3'):
        luckyd()
    elif (select == '4'):
        lotto()
    elif (select == '9'):
        print('Quitting...')
        return
    else:
        print('-Invalid selection-')
    return

def P17():
    ans = 'y'
    while (ans.upper() == 'Y'):
        print('\n' * 40)
        main()
        print('\n')
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P17 started at: ',
      datetime.now())
P17()
print('Program P17 ended at: ',
      datetime.now())

