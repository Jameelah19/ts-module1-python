
while True:
    try:
        fraction = input('Enter a fraction: ')
        numerator, denominator = fraction.split("/")
        numerator = int(numerator)
        denominator = int(denominator)
    
        fuel_price_percent = round(numerator / denominator * 100)
        if numerator > denominator:
            print('Large numerator')
        else:
            break
    except ValueError:
        print("Invalid Input")
    except ZeroDivisionError:
        print('Denominator cannot be zero')



if fuel_price_percent <= 1:
    print("E")
elif fuel_price_percent >= 99:
    print("F")
else:
    print(f'{fuel_price_percent}%')
 



