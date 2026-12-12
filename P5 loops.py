
tbcod = input('Select table code(A = addition, S = subtract, M = multiply, D = divide): ')
y = float(input('Enter number for table: '))

if (tbcod == 'A'):
    z = range(1, 11, 1)
    for x in z:
        a = y + x
        print(a, '=', y, '+', x)   
elif (tbcod == 'S'):
    z = range(1, 11, 1)
    for x in z:
        a = y - x
        print(a, '=', y, '-', x)
elif (tbcod == 'M'):
    z = range(1, 11, 1)
    for x in z:
        a = y * x
        print(a, '=', y, '*', x)
elif (tbcod == 'D'):
    z = range(1, 11, 1)
    for x in z:
        a = y / x
        print(a, '=', y, '/', x)
