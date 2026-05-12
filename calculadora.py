import time

while True:
   time.sleep(5)
   print("calculadora magica-----------------------------------------------------------------------------------------")
   x = int(input("ingresa el primer numero:"))
   z = int(input("ingresa el segundo numero:"))
   digito = input("ingresa un digito")

   if digito == "+":
      print(x+z)

   elif digito == "-":
      print(x-z)

   elif digito == "*":
      print(x*z)

   elif digito == "/":
      print(x/z)

   else:
      print("Este digito no es compatible")
   
