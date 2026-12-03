try:
    number = int(input('Enter a number here:'))
    print('The number entered is:', number)
except ValueError as ex:
    print('Exception:', ex)
