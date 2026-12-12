from datetime import *
import sys
sys.setrecursionlimit(1000) #1,023 is the maximum input limit here

def rec(a):
    if a == 0:
        return 0
    else:
        return a + rec(a-1)

def main():
    st = 'start'
    while (st == 'start'):
        try:
            inp = int(input('enter number: '))
            
        except (ValueError, TypeError):
            print('error - input must be an integer')
            st = 'stop'
            break
            
        if (inp < 0):
            print('error - input cannot be negative')
            st = 'stop'
            break
        else:
            total = rec(inp)
            print('Sum: ', total)
    return

def P16():
    ans = 'y'
    while (ans.upper() == 'Y'):
        
        print('\n')
        main()
        print('\n')
        
        ans = input('Run Again y = yes n = no: ')
    return
print('Program P16 started at: ',
      datetime.now())
P16()
print('Program P16 ended at: ',
      datetime.now())

