Fname = input('Enter first name:')
Lname = input('Enter last name:')
Adrs = input('Enter address:')
City = input('Enter city name:')
Stcode = input('Type in the first two letters of your state:')
Zcode = input('Enter zipcode')

Wname = Fname + " " + Lname
CSZ = City + "," + " " + Stcode + " " + Zcode

print('\n')
print(Wname)
print(Adrs)
print(CSZ)
print('\n'*3)
input('Press enter to exit:')
