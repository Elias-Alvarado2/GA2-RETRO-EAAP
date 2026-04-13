#EAAP
#RETROALIMENTACION GA2
#Ejercicio 8
cantidad=float(input("¿Cantidad a invertir?"))
interes=float(input("¿Interés porcentual anual?"))
años=int(input("¿Número de años?"))
print("Capital final: "+str(round(cantidad*(interes/100+1)**años, 2)))
