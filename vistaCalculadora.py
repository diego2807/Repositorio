import calculadora as cal


def InciarApp ():
    print ("1. Calcular IMC 2. Calcular TMB 3. Calculo de calorias en reposo 4. calcculo de calorias a adelgazar 5. porcentaje de grasa")
    opcion = input("Digite la opcion a calcular: ")     
    #if opcion==1:
   # elif opcion==2:
        #aqui va a llamar
    if opcion == "3":
        edad = int(input("Digite su edad en años: "))
        altura = float(input("Digite su altura en cm: "))
        peso = int(input("Digite su peso en kg: "))
        calorias_en_reposo = cal.Calculo_de_calorias_en_reposo(peso, altura, edad)
        print(f"Sus calorías en reposo son: {calorias_en_reposo}")
    #elif opcion==4:
        #aqui va a llamar
    #else opcion==5:
        #aqui va a llamar
InciarApp()