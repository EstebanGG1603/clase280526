# calculadora.py

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

# Pruebas manuales
if __name__ == "__main__":
    num1 = 10
    num2 = 5
    print(f"Suma: {num1} + {num2} = {sumar(num1, num2)}")
    print(f"Resta: {num1} - {num2} = {restar(num1, num2)}")