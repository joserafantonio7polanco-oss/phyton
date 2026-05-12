import time
while True:
    
    
    print("----------------------------------------------------------------")
    c = int(input("ingresa el precio de las inversiones realizadas:"))
    print("----------------------------------------------------------------")
    i = int(input("ingresa el intereses (sin el signo):"))
    print("----------------------------------------------------------------")
    p = input("elige la opcion de pago d=diaria m=mensual o a=anual:")
    print("----------------------------------------------------------------")
    
    x = i / 100 
    y = x * c

    if p == "d":
      z = y / 365
      print("tiene que pagar:",z,"diarios")
      print("----------------------------------------------------------------")

    if p == "m":
      z = y / 12
      print("tiene que pagar:",z,"mensuales")
      print("----------------------------------------------------------------")  

    if p == "a":
      print("tiene que pagar:",y,"anuales")
      print("----------------------------------------------------------------")
    
    time.sleep(3)




     

