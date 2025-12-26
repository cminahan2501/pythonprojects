#Write out a welcome message

print('Welcome to my temp converter')
#Getr input from users
fTemp = float(input('What is the temp'))

sScale = input('Farenheit or celsius')

if sScale == 'F' or sScale =='f':
    if fTemp > 212:
        print('Temp cannot be greater than 212')
    
    elif fTemp <= 212:
        print(f"The Celsius Equivalent to Fahrenheit is {(5.0 / 9) * (fTemp - 32):.1f}")

elif sScale == 'C' or sScale == 'c':
    if fTemp > 100:
        print('Temp cannot be greater than 100')
    
    elif fTemp <= 100:
        print(f"The Farenheit equivalent is {((9.0 / 5.0) * fTemp ) + 32:.1f}")
else:
    print("you must enter f or c")

