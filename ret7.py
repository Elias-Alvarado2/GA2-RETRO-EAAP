#EAAP
#RETROALIMENTACION GA2
#Ejercicio 7
peso=int(input("Ingrese su peso en kg: "))
estatura=input("Ingrese su estatura en metros: ")
imc=round(float(peso)/float(estatura)**2, 2)
print("Su índice de masa corporal es: ", str(imc))