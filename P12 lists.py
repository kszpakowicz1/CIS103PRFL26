
from datetime import *

def main():
    inputfile = 'C:/temp/P12 txtfiles/Rainfall for Chicago 2017.txt'
    infile = open(inputfile, 'r')

    rlist = []

    print('file point: ', infile)
    print('\n')

    print('Rainfall for Chicago(2017)')
    print('--------------------------')
    
    line = ''
    line = infile.readline()

    while (line != ''):
        
        print(line)
        
        ls = line.split(':')
        #print(ls[1])
        rnfall = float(ls[1])
        rlist.append(rnfall)
        #print(rnfall)
        
        line = infile.readline()

    print('--------------------------')    
    print('Highest: ', max(rlist))
    print('Lowest: ', min(rlist))
    print('Total: ', sum(rlist))
    print('Average: ', sum(rlist) / len(rlist))
    
    infile.close()
    print('\n')
    return()

def P12():
    ans = 'y'
    while (ans.upper() == 'Y'):
        
        print('\n')
        main()
        
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P12 started at: ',
      datetime.now())
P12()
print('Program P12 ended at: ',
      datetime.now())
