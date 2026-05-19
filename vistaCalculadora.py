import calculadora as cal

def IniciarApp():
    print("1. Calcular IMC 2. Calcular TMB 3. Calculo de calorias en reposo")
    opcion = input("Digite la opcion a calcular: ")
    
    if opcion == "1":
        print("ejecutar calculadora de IMC", cal.CalcularIMC)
        peso = float(input("Digite su peso en KG: "))
        altura = float(input("Digite su altura en Metros: "))
        resultado = cal.CalcularIMC(peso, altura)
        print(f"Su IMC es de: {resultado}")
IniciarApp ()