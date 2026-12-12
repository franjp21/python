from funciones_para_la_calculadora import *
from ecuaciones import *
from resolver_ecuaciones import *

from math import pi

#calculadora aritmetica
def calculadora_aritmetica():
    opcion = pedir_opcion(
        "\nElige una operación:"
        "\n1. Suma"
        "\n2. Resta"
        "\n3. Multiplicación"
        "\n4. División"
        "\n5. Potencia"
        "\n6. Raíz"
        "\n7. Logaritmo"
        "\n8. Notación científica"
        "\n9. Factorial"
        "\n10. Pi"
        "\n11. Euler"
        "\nOpción: ",
        1,
        11,
    )

    if opcion == 9:
        numero = pedir_opcion("Escribe un número entero de 0 a 100: ", 0, 100)
        resultado = factorial(numero)
        return guardar_en_historial(f"{numero}!", resultado)

    elif opcion == 10:
        decimales = pedir_opcion(
            "¿Cuántos decimales de pi quieres ver?: ",
            0,
            1000000000000000,
        )
        resultado = pi_sympy.evalf(decimales + 1)
        return guardar_en_historial(f"Pi con {decimales} decimales", resultado)

    elif opcion == 11:
        decimales = pedir_opcion(
            "¿Cuántos decimales de Euler quieres ver?: ",
            0,
            1000000000000,
        )
        resultado = E.evalf(decimales + 1)
        return guardar_en_historial(f"Euler con {decimales} decimales", resultado)

    numero1 = pedir_numero("Escribe el primer número: ")
    numero2 = pedir_numero("Escribe el segundo número: ")

    if opcion == 1:
        resultado = numero1 + numero2
        operacion = f"{numero1} + {numero2}"

    elif opcion == 2:
        resultado = numero1 - numero2
        operacion = f"{numero1} - {numero2}"

    elif opcion == 3:
        resultado = numero1 * numero2
        operacion = f"{numero1} x {numero2}"

    elif opcion == 4:
        while numero2 == 0:
            print("No se puede dividir por cero.")
            numero2 = pedir_numero("Escribe otro divisor: ")

        resultado = numero1 / numero2
        operacion = f"{numero1} / {numero2}"

    elif opcion == 5:
        resultado = numero1 ** numero2
        operacion = f"{numero1} elevado a {numero2}"

    elif opcion == 6:
        if numero2 == 0:
            print("El índice de la raíz no puede ser cero.")
            return ""

        resultado = root(numero1, numero2)
        operacion = f"Raíz de {numero1} con índice {numero2}"

    elif opcion == 7:
        if numero1 <= 0 or numero2 <= 0 or numero2 == 1:
            print(
                "El número y la base deben ser positivos, "
                "y la base no puede ser 1."
            )
            return ""

        resultado = log(numero1, numero2)
        operacion = f"Logaritmo de {numero1} en base {numero2}"

    else:
        resultado = numero1 * 10 ** numero2
        operacion = f"{numero1} x 10 elevado a {numero2}"

    return guardar_en_historial(operacion, resultado)

#geometria
def calculadora_geometrica():
    opcion = pedir_opcion(
        "\nElige una figura:"
        "\n1. Área del cuadrado"
        "\n2. Área y perímetro del rectángulo"
        "\n3. Área y perímetro del triángulo"
        "\n4. Área y perímetro del círculo"
        "\n5. Volumen del cubo"
        "\n6. Volumen de una caja"
        "\n7. Volumen del cilindro"
        "\nOpción: ",
        1,
        7,
    )

    if opcion == 1:
        lado = pedir_numero("Escribe la medida del lado: ")

        if lado <= 0:
            print("La medida debe ser mayor que cero.")
            return ""

        area = lado * lado
        return guardar_en_historial("Área del cuadrado", area)

    elif opcion == 2:
        base = pedir_numero("Escribe la base: ")
        altura = pedir_numero("Escribe la altura: ")

        if base <= 0 or altura <= 0:
            print("Las medidas deben ser mayores que cero.")
            return ""

        area = base * altura
        perimetro = 2 * (base + altura)
        resultado = f"Área: {area}, perímetro: {perimetro}"
        return guardar_en_historial("Rectángulo", resultado)

    elif opcion == 3:
        base = pedir_numero("Escribe la base: ")
        altura = pedir_numero("Escribe la altura: ")
        lado1 = pedir_numero("Escribe el primer lado: ")
        lado2 = pedir_numero("Escribe el segundo lado: ")

        if base <= 0 or altura <= 0 or lado1 <= 0 or lado2 <= 0:
            print("Las medidas deben ser mayores que cero.")
            return ""

        area = base * altura / 2
        perimetro = base + lado1 + lado2
        resultado = f"Área: {area}, perímetro: {perimetro}"
        return guardar_en_historial("Triángulo", resultado)

    elif opcion == 4:
        radio = pedir_numero("Escribe el radio: ")

        if radio <= 0:
            print("El radio debe ser mayor que cero.")
            return ""

        area = pi * radio ** 2
        perimetro = 2 * pi * radio
        resultado = f"Área: {area}, perímetro: {perimetro}"
        return guardar_en_historial("Círculo", resultado)

    elif opcion == 5:
        lado = pedir_numero("Escribe la medida del lado: ")

        if lado <= 0:
            print("La medida debe ser mayor que cero.")
            return ""

        volumen = lado ** 3
        return guardar_en_historial("Volumen del cubo", volumen)

    elif opcion == 6:
        largo = pedir_numero("Escribe el largo: ")
        ancho = pedir_numero("Escribe el ancho: ")
        altura = pedir_numero("Escribe la altura: ")

        if largo <= 0 or ancho <= 0 or altura <= 0:
            print("Las medidas deben ser mayores que cero.")
            return ""

        volumen = largo * ancho * altura
        return guardar_en_historial("Volumen de la caja", volumen)
    
    else:
        radio = pedir_numero("Escribe el radio de la base: ")
        altura = pedir_numero("Escribe la altura: ")

        if radio <= 0 or altura <= 0:
            print("Las medidas deben ser mayores que cero.")
            return ""

        volumen = pi * radio ** 2 * altura
        return guardar_en_historial("Volumen del cilindro", volumen)


def calculadora_ecuaciones():
    opcion = pedir_opcion(
        "\nElige un tipo de ecuación:"
        "\n1. Lineales        (2x + 3 = 11)"
        "\n2. Cuadráticas     (x^2 - 5x + 6 = 0)"
        "\n3. Complejas       (x^3 - 4x = 0)"
        "\n4. Sistemas        (2x + y = 5  y  x - y = 1)"
        "\nOpción: ",
        1,
        4,
    )

    if opcion == 4:
        return resolver_sistema()

    return resolver_ecuacion()

def calcular_promedio():
    cantidad = pedir_opcion(
        "¿Cuántas notas quieres promediar?: ",
        1,
        100,
    )
    suma = 0

    for numero in range(cantidad):
        nota = pedir_numero(f"Escribe la nota número {numero + 1}: ")
        suma = suma + nota
        
    promedio = quitar_decimal(suma / cantidad)
    return guardar_en_historial("Promedio", promedio)
