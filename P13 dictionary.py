from datetime import *
#dictionary, if in, if not in, try…except

def main():

    numdict = {1:'I',2:'II',3:'III',4:'IV',5:'V',6:'VI',7:'VII',8:'VIII',9:'IX',
               10:'X',11:'XI',12:'XII',13:'XIII',14:'XIV',15:'XV',
               16:'XVI',17:'XVII',18:'XVIII',19:'XIX',20:'XX',21:'XXI',
               22:'XXII',23:'XXIII',24:'XXIV'}
    #print(numdict)
    print('\n')

    state = 'start'   
    while (state == 'start'):
        try:
            ninp = int(input('Enter a whole number: '))
        except (ValueError, TypeError):
            print('input must be a number(integer)')
            state = 'stop'
            print('\n')
            print(numdict)
            break
        if ninp == (''):
            print('input cannot be blank')
            state = 'stop'
            print('\n')
            print(numdict)
            break
        elif ninp <= 0:
            print('input cannot be zero or negative')
            state = 'stop'
            print('\n')
            print(numdict)
            break
            
        #if num is valid run it through dic.
        if ninp in numdict:
            print('Roman numeral: ', numdict[ninp])
            
        elif ninp not in numdict:
            
            print(ninp, 'is not in the dictionary.')
            ans2 = input('Add number to dictionary?(y = yes n = no): ')
            
            if ans2 == 'y':
                roman = '' #string starts off empty
                values = [(100, 'C'), (90, 'XC'),(50, 'L'), (40, 'XL'),
                          (10, 'X'),(9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')]
                                                                    #(value, numeral)
                #Logic for assigning Roman numerals from user input:
                inp = ninp
                for value, numeral in values:
                    while inp >= value: 
                        roman += numeral #adds current roman num. to existing string(roman)
                        inp -= value #subtracts from total as roman num. are assigned
                numdict[ninp] = roman #adds the new number to dictionary
                
                print('Added to dictionary')
                print('Roman numeral:', numdict[ninp])

            else:
                print('Number was not added to dictionary')
        print()
    return

def P13():
    ans = 'y'
    while (ans.upper() == 'Y'):
        main()
        print('\n')
        ans = input('Run Again y = yes n = no: ')
    return

print('Program P13 started at: ',
      datetime.now())
print('\n')
P13()
print('Program P13 ended at: ',
      datetime.now())

