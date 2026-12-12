# property tax calculator 2

#Property Tax Rate is:  7.149 from pgrm 1

def getinput(msg):
    xin = float(input(msg))
    return xin

def main():
    print('\n'*2)
    AssesmentLevel = .10
    HomeOwnerEx = 500.43
    SeniorCEX = 357.45
    PropertyValue = getinput('Enter value of property: ') #259440
    LocalTaxRate = getinput('Enter loacal tax rate: ') #7.149
    StateEqualizer = getinput('Enter state equalizer rate: ') #2.803
    #newline to convert LocalTaxRate into percent:
    LocalTaxRateP = (LocalTaxRate / 100)
    print('\n'*2)
    
    AssesedValue = PropertyValue * AssesmentLevel
    
    EqualizeValue = AssesedValue * StateEqualizer
    
    PropertyTaxBefore = EqualizeValue * LocalTaxRateP #new variable
    
    TotalPropertyTax = PropertyTaxBefore - HomeOwnerEx - SeniorCEX
    
    print('\n'*2)
    print(' Property tax due: ', TotalPropertyTax)
    print('\n'*2)
    return
main()


#output should be 4,341(dollar amount)
