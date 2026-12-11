country_code = {'India' : '0091',
                'Australia' : '0025',
                'Nepal' : '00977',
                'Germany' : '00234',
                'Spain' : '00432',
                'Portgal' : '00567',
                'France' : '1023'}

print("Country code for India -")
print(country_code.get('India', 'Not Found'))

print("Country code for Germany -")
print(country_code.get('Germany', 'Not Found'))

print("Country code for Australia -")
print(country_code.get('Australia', "Not Found"))

print("Country code for Japan -")
print(country_code.get('Japan', "Not Found"))

print("Country code for Netherlands -")
print(country_code.get('Netherlands', "Not Found"))

print("Country code for Portugal -")
print(country_code.get('Portugal', "Not Found"))

print("Country code for France -")
print(country_code.get('France', "Not Found"))

print("Country code for United States -")
print(country_code.get('United States', "Not Found"))