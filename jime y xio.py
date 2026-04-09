num1 = 25
num2 = 5
num3 = 2

def dividir(num1, num2, num3):
    resultado = num1
    for num in [num2, num3]:  
        resultado /= num
    return resultado

def analizar_division(num1, num2, num3):
    resultado = dividir(num1, num2, num3)
    
    if resultado > 1:
        return "Resultado mayor a 1"
    elif resultado == 1:
        return "Resultado igual a 1"
    else:
        return "Resultado menor a 1"

def mostrar_division(num1, num2, num3):
    resultado = dividir(num1, num2, num3)
    analisis = analizar_division(num1, num2, num3)
    
    print("Números:", num1, num2, num3)
    print("División:", resultado)
    print("Análisis:", analisis)

mostrar_division(num1, num2, num3)