
ans = 'y'
     
while ((ans == 'y') or (ans == 'Y')):

     print('\n')
     print('---------------------')
     print('Calorie Table Program')
     print('---------------------')
     print('\n')

     #a = run minutes
     #b = calories
     #c = run total
     #d = calories total
     astring = 0
     a = int(0)
     b = float(0)
     c = int(0)
     d = float(0)

     astring = input('Enter running minutes: ')
     astringlen = len(astring)
     if astring.isspace():
          print('running minutes can not be blank')
     elif astringlen == 0:
          print('running minutes can not be blank')
     else:
          a = int(astring)
          if a < 5:
               print('running minutes must be greater than 5')
          
          while (a > 5) and (c != a) and (c < (a - 4)):
               c = c + 5
               d = b + (4.33*c)
               print('minutes: ', c, 'calories: ', d)
     

     ans = input('\nContinue y/n -> ')
print('--done--')
          
