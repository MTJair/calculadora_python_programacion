def suma():
    print("\nElegiste suma, ¿que numeros quieres sumar? \n")
    valor1 = int(input("primer valor: "))
    valor2 = int(input("segundo valor: "))
    resultado = valor1 + valor2
    print("\nResultado: ",resultado)

def resta():
    print("\nElegiste resta, ¿que numeros quieres restar? \n")
    valor1 = int(input("primer valor: "))
    valor2 = int(input("segundo valor: "))
    resultado = valor1 - valor2
    print("\nResultado: ",resultado)

def multiplicacion():
    print("\nElegiste multiplicación, ¿que numeros quieres multiplicar? \n")
    valor1 = int(input("primer valor: "))
    valor2 = int(input("segundo valor: "))
    resultado = valor1 * valor2
    print("\nResultado: ",resultado)

def division():
    print("\nElegiste división, ¿que numeros quieres dividir? \n")
    valor1 = float(input("primer valor: "))
    valor2 = float(input("segundo valor: "))
    resultado = valor1 / valor2
    print("\nResultado: ",resultado) 

def potencia():
    print("\nElegiste potencia \n")
    valor1 = int(input("numero a elevar: "))
    valor2 = int(input("potencia: "))
    resultado = valor1 ** valor2
    print("\nResultado: ",resultado)

def factorial():
    print("\nElegiste factorial \n")
    valor1 = int(input("¿que número?: "))
    resultado = 1
    for i in range (2, valor1 + 1):
        resultado = resultado * i
    print("\nResultado: ",resultado)   





#interface
while True:
    print("\nBienvenido a la calculadora, ¿que operacion quieres hacer?")
    print("""
    1 - Suma
    2 - Resta
    3 - Multiplicación
    4 - División
    5 - Potencia
    6 - Factorial
    7 - Salir
    """)
        
    which = int(input("inserta que operación quieres: ")) 
    if (which==1):
        suma()
    if (which==2):
        resta()
    if (which==3):
        multiplicacion()
    if (which==4):
        division()
    if (which==5):
        potencia()
    if (which==6):
        factorial()

    if (which == 7):
        print("Hasta luego")
        break 



#interface