
#if, len, isspace, isalpha

name = input('Enter your first name: ')
lenname = len(name)

namemsg = (' valid')
if (lenname < 3) and (lenname > 0):
     namemsg = (' Name too short')
elif lenname == 0:
     namemsg = (' Name cannot be blank')
elif name.isspace():
     namemsg = (' Name cannot be blank')
elif name.isnumeric():
     namemsg = (' Name must be alphabetic')

accnum = input('Enter your account number: ')
lennum = len(accnum)

nummsg = (' valid')
if accnum.isspace():
     nummsg = ' Account number cannot be blank'
elif lennum == 0:
     nummsg = ' Account number cannot be blank'
elif lennum != 9:
     nummsg = ' Account number must be 9 digits'
elif accnum.isalpha():
     nummsg = ' Account number must be numeric'

payment = input('Enter your payment amount: ')
lenpay = len(payment)

paymsg = (' valid')
if payment.isspace():
     paymsg = ' Payment cannot be blank'
elif lenpay  == 0:
     paymsg = ' Payment cannot be blank'
else:
     fpayment = float(payment)
     if fpayment < 0:
          paymsg = ' Payment cannot be negative'
     if fpayment == 0:
          paymsg = ' Payment cannot be zero'
     
print('\n'*2)

print('Name: ', name, namemsg)
print('Account number: ', accnum, nummsg)
print('Payment: $', payment, paymsg)

print('\n'*2)

input('Press the enter key to exit ')
