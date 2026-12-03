try:
    num1 = int(input('Enter a number:'))
    num2 = int(input('Enter a number again:'))
    result = num1 / num2
    print('The answer is...', result)
except ZeroDivisionError:
    print('Division by zero is a error!!!!!!!')
except ValueError:
    print('please enter a whole number')
except:
    print('Wrong input!!!!!')
else:
    print('Wow nothing went wrong')
finally:
    print('This will execute no matter what!')
