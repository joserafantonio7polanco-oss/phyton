consumo = int((input)("ingrese un numero"))
consumo2 = consumo / 3

if consumo <= 200 or consumo >=200:
    print(consumo2*6.17) 
if consumo >=300:
    print(consumo2*8.71) 
if consumo >=400:
    print(consumo2*13.04) 

total = consumo2*6.17 + consumo2*8.71 + consumo2*13.04 

print(total)

