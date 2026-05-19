import calculadora as cal
#aqui van las funciones
def Calculo_de_calorias_en_reposo (peso: int, altura:float , edad:int):
    calorias_en_reposo = (10 * peso) + (6.25 * altura) - (5 * edad) + 5
    return calorias_en_reposo

