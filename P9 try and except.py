
from datetime import *

#Converts Acres(A) to Hectares(H):
def atoh():
     try:
          A = float(input('Enter acres: '))
          if (A >= 0):
               H = A * 0.4047
               print(A, 'converts to', H, 'hectares')
          else:
               print('input error - cannot be negative')
               
     except (ValueError, TypeError):
          print('input error - must be a number')
     except:
          print('unknown input error')
     return

#Converts Quarts(Q) to Liters(L):
def qtol():
     try:
          Q = float(input('Enter quarts: '))
          if (Q >= 0):
               L = Q * 0.946353
               print(Q, 'converts to', L, 'liters')
          else:
               print('input error - cannot be negative')   
     except (ValueError, TypeError):
          print('input error - must be a number')
     except:
          print('unknown input error')
     return

#Converts Fahrenheit(F) to Kelvin(K):
def ftok():
     try:
          F = float(input('Enter Fahrenheit: '))
          K = (F - 32) * (5/9) + 273.15
          print(F, 'converts to', K, 'kelvin')
     except (ValueError, TypeError):
          print('input error - must be a number')
     except:
          print('unknown input error')
     return

#main function:
def P09():
    ans = 'y'
    while (ans.upper() == 'Y'):
        print('\n')
        print('Conversion Program')
        print('\n')
        atoh()
        print('-'*10)
        qtol()
        print('-'*10)
        ftok()
        print('-'*10)
        print('\n')
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P09 started at: ',
      datetime.now())

P09()

print('Program P09 ended at: ',
      datetime.now())
