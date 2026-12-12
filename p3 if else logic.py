print('\n')
pounds = float(input('Number of pounds to be purchased: '))
print('\n')
discount = 0
if (pounds <= 0):
    print('Pounds must be a positive number')
else:
    grssale = 0.99 * pounds

    if (pounds >= 10) and (pounds <= 99.99):
        discount = grssale * 0.1
    if (pounds >= 100) and (pounds <= 999.99):
        discount = grssale * 0.2
    if (pounds >= 1000) and (pounds <= 9999.99):
        discount = grssale * 0.3
    if (pounds >= 10000):
        discount = grssale * 0.4

    fnlamount = grssale - discount

    print('Number of pounds: ', pounds)
    print('Gross sales: ', ('$'), grssale)
    print('Discount: ',  ('$'), discount)
    print('Final Amount: ',  ('$'), fnlamount)

print('\n')
input('Press enter to quit: ')
