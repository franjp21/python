import os
from math import pi

from sympy import Add, E, Poly, Pow, Rational, Symbol, degree, exp, expand
from sympy import expand_log, factor, factor_list, factorial, log, logcombine
from sympy import pi as pi_sympy, root, solve, sqrt as sqrt_sympy, together
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy.parsing.sympy_parser import implicit_multiplication_application
from sympy.parsing.sympy_parser import convert_xor, rationalize


archivo_historial = "historial.txt"
historial = []

if os.path.exists(archivo_historial):
    archivo = open(archivo_historial, "r", encoding="utf-8")
    historial = archivo.read().splitlines()
    archivo.close()


def quitar_decimal(numero):
    try:
        numero_entero = int(numero)

        if numero == numero_entero:
            return numero_entero
    except (TypeError, ValueError, OverflowError):
        pass

    return numero


def pedir_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            return quitar_decimal(numero)
        except ValueError:
            print("Debes escribir un número.")


def pedir_opcion(mensaje, minimo, maximo):
    while True:
        try:
            opcion = int(input(mensaje))

            if minimo <= opcion <= maximo:
                return opcion

            print("Esa opción no está disponible.")
        except ValueError:
            print("Debes escribir un número entero.")


def guardar_en_historial(operacion, resultado, separador="="):
    resultado = quitar_decimal(resultado)
    linea = f"{operacion} {separador} {resultado}"
    historial.append(linea)

    archivo = open(archivo_historial, "a", encoding="utf-8")
    archivo.write(linea + "\n")
    archivo.close()

    return f"\nResultado: {resultado}"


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


x = Symbol("x")
y = Symbol("y")


def mostrar(algo):
    texto = str(algo)
    texto = texto.replace("**", "^")
    texto = texto.replace("*", "")
    texto = texto.replace("log(", "ln(")
    texto = texto.replace("exp(", "e^(")
    texto = texto.replace("I", "i")
    texto = texto.replace("pi", "π")
    return texto


def mostrar_solucion(numero):
    texto = mostrar(numero)

    if numero.is_integer:
        return texto

    if "." in texto:
        return mostrar(numero.evalf(6)) + " (aprox.)"

    if len(texto) > 30:
        return mostrar(numero.evalf(6)) + " (aprox.)"

    if numero.is_real:
        return texto + f" (≈ {float(numero):.6g})"

    return texto


def unir_soluciones(soluciones):
    if len(soluciones) == 0:
        return "Sin solución"

    textos = []

    for solucion in soluciones:
        textos.append("x = " + mostrar_solucion(solucion))

    return ", ".join(textos)


def escribir_suma(terminos):
    texto = ""

    for termino in terminos:
        if termino == 0:
            continue

        parte = mostrar(termino)

        if texto == "":
            texto = parte
        elif parte.startswith("-"):
            texto = texto + " - " + parte[1:]
        else:
            texto = texto + " + " + parte

    if texto == "":
        return "0"

    return texto


def pasar_a_la_izquierda(izquierda, derecha):
    if derecha == 0:
        return

    terminos = list(izquierda.as_ordered_terms())

    print("   Pasamos a la izquierda, cambiando el signo:")

    for termino in derecha.as_ordered_terms():
        print(f"   {mostrar(termino)} pasa como {mostrar(-termino)}")
        terminos.append(-termino)

    print(f"   {escribir_suma(terminos)} = 0")


def leer_lado(texto):
    texto = texto.lower()
    texto = texto.replace("²", "^2")
    texto = texto.replace("³", "^3")
    texto = texto.replace("√", "sqrt")
    texto = texto.replace(",", ".")

    sobra = texto

    for permitido in ["sqrt", "log", "ln", "x", "y", "e"]:
        sobra = sobra.replace(permitido, "")

    for caracter in sobra:
        if caracter not in "0123456789.+-*/^() ":
            raise ValueError

    texto = texto.replace("log(", "(1/log(10))*log(")
    texto = texto.replace("ln(", "log(")

    nombres = {"x": x, "y": y, "e": E, "sqrt": sqrt_sympy, "log": log}

    reglas = standard_transformations + (
        implicit_multiplication_application, convert_xor, rationalize)

    return parse_expr(texto, local_dict=nombres, transformations=reglas)


def pedir_ecuacion():
    while True:
        texto = input("Escribe la ecuación: ")

        try:
            partes = texto.split("=")

            if len(partes) == 2:
                izquierda = leer_lado(partes[0])
                derecha = leer_lado(partes[1])
                return texto, izquierda, derecha
        except Exception:
            pass

        print("No entendí la ecuación. Ejemplo: 2x + 3 = 11")


def es_solucion(ecuacion, valor):
    resultado = ecuacion.subs(x, valor).evalf()

    try:
        return abs(complex(resultado)) < 0.000001
    except TypeError:
        return False


def comprobar(ecuacion, candidatas):
    buenas = []

    for valor in candidatas:
        if es_solucion(ecuacion, valor):
            print(f"   x = {mostrar_solucion(valor)} sirve")
            buenas.append(valor)
        else:
            print(f"   x = {mostrar_solucion(valor)} NO sirve")

    return buenas


def resolver_lineal(izquierda, derecha):
    izquierda = expand(izquierda)
    derecha = expand(derecha)

    a = izquierda.coeff(x)
    b = izquierda - a * x
    c = derecha.coeff(x)
    d = derecha - c * x

    print(f"2. Ordenamos cada lado: {mostrar(izquierda)} = {mostrar(derecha)}")
    print("3. Las x van a la izquierda y los números a la derecha.")
    print("   Lo que cambia de lado, cambia de signo:")

    if c != 0:
        print(f"   {mostrar(c * x)} pasa a la izquierda como {mostrar(-c * x)}")

    if b != 0:
        print(f"   {mostrar(b)} pasa a la derecha como {mostrar(-b)}")

    print(f"   {escribir_suma([a * x, -c * x])} = {escribir_suma([d, -b])}")

    total_x = a - c
    total_numero = d - b
    print(f"4. Juntamos: {mostrar(total_x * x)} = {mostrar(total_numero)}")

    if total_x == 0:
        if total_numero == 0:
            return "Infinitas soluciones"

        return "Sin solución"

    resultado = total_numero / total_x
    print(f"5. El {total_x} que multiplica a la x pasa dividiendo:")
    print(f"   x = {total_numero} / {total_x}")
    print(f"   x = {resultado}")
    print("6. Comprobación, reemplazando la x:")
    print(f"   Lado izquierdo: {mostrar(izquierda.subs(x, resultado))}")
    print(f"   Lado derecho: {mostrar(derecha.subs(x, resultado))}")

    return "x = " + mostrar_solucion(resultado)


def resolver_cuadratica(izquierda, derecha):
    izquierda = expand(izquierda)
    derecha = expand(derecha)
    ecuacion = expand(izquierda - derecha)
    a = ecuacion.coeff(x, 2)
    b = ecuacion.coeff(x, 1)
    c = ecuacion.coeff(x, 0)
    discriminante = b ** 2 - 4 * a * c

    x1 = expand((-b + sqrt_sympy(discriminante)) / (2 * a))
    x2 = expand((-b - sqrt_sympy(discriminante)) / (2 * a))

    print(f"2. Ordenamos: {mostrar(izquierda)} = {mostrar(derecha)}")
    pasar_a_la_izquierda(izquierda, derecha)

    print(f"3. Identificamos: a = {a}, b = {b}, c = {c}")
    print(f"4. Discriminante: D = b² - 4ac = {discriminante}")

    if discriminante > 0:
        print("   Como D > 0, hay dos soluciones reales.")
    elif discriminante == 0:
        print("   Como D = 0, hay una sola solución.")
    else:
        print("   Como D < 0, hay dos soluciones complejas.")

    print("5. Usamos la fórmula: x = (-b ± √D) / (2a)")
    print(f"   x = ({-b} ± √({discriminante})) / ({2 * a})")

    if discriminante == 0:
        return "x = " + mostrar_solucion(x1)

    return f"x1 = {mostrar_solucion(x1)}, x2 = {mostrar_solucion(x2)}"


def resolver_factorizando(izquierda, derecha):
    ecuacion = izquierda - derecha

    fraccion = together(ecuacion)
    numerador, denominador = fraccion.as_numer_denom()
    numerador = expand(numerador)

    print(f"2. Ordenamos: {mostrar(izquierda)} = {mostrar(derecha)}")
    pasar_a_la_izquierda(izquierda, derecha)

    prohibidos = []

    if denominador.has(x):
        prohibidos = solve(denominador, x)
        print(f"   El denominador {mostrar(denominador)} no puede ser 0.")

    if not numerador.has(x):
        return "Sin solución"

    print(f"3. Factorizamos: {mostrar(factor(numerador))} = 0")
    print("4. Igualamos cada factor a 0:")

    soluciones = []
    factores = factor_list(numerador)[1]

    for parte in factores:
        factor_actual = parte[0]

        if not factor_actual.has(x):
            continue

        polinomio = Poly(factor_actual, x)

        if polinomio.degree() <= 2:
            raices = solve(factor_actual, x)
        else:
            raices = polinomio.nroots()

        for raiz in raices:
            texto = mostrar_solucion(raiz)

            if raiz in prohibidos:
                print(f"   x = {texto} se descarta (anula el denominador)")
            else:
                print(f"   {mostrar(factor_actual)} = 0  ->  x = {texto}")
                soluciones.append(raiz)

    return unir_soluciones(soluciones)


def resolver_con_raiz(ecuacion, raiz):
    ecuacion_abierta = expand(ecuacion)
    numero = ecuacion_abierta.coeff(raiz)
    resto = ecuacion_abierta - numero * raiz

    if numero == 0 or numero.has(x) or not resto.is_polynomial(x):
        return None

    otro_lado = -resto / numero

    nueva = expand(raiz.base - otro_lado ** 2)

    pasan = []

    for termino in resto.as_ordered_terms():
        pasan.append(-termino)

    print("2. Dejamos la raíz sola (lo que pasa de lado cambia de signo):")

    if numero == 1:
        print(f"   {mostrar(raiz)} = {escribir_suma(pasan)}")
    else:
        print(f"   {mostrar(raiz)} = ({escribir_suma(pasan)}) / {numero}")

    if numero != 1 or escribir_suma(pasan) != mostrar(otro_lado):
        print(f"   {mostrar(raiz)} = {mostrar(otro_lado)}")
    print("3. Elevamos al cuadrado los dos lados:")
    print(f"   {mostrar(raiz.base)} = {mostrar(expand(otro_lado ** 2))}")
    print("4. Juntamos todo para resolver:")
    pasar_a_la_izquierda(raiz.base, expand(otro_lado ** 2))
    print("5. Comprobamos en la ecuación original:")

    soluciones = comprobar(ecuacion, solve(nueva, x))
    return unir_soluciones(soluciones)


def resolver_exponencial(ecuacion):
    numero, parte_con_x = ecuacion.as_independent(x, as_Add=True)
    multiplicador, potencia = parte_con_x.as_independent(x, as_Add=False)
    base, exponente = potencia.as_base_exp()

    if base.has(x) or not exponente.is_polynomial(x) or not exponente.has(x):
        return None

    valor = -numero / multiplicador

    print("2. Dejamos la potencia sola:")

    if numero != 0:
        print(f"   {mostrar(numero)} pasa a la derecha como {mostrar(-numero)}")

    if multiplicador != 1:
        print(f"   {multiplicador} está multiplicando y pasa dividiendo")
        print(f"   {mostrar(potencia)} = {mostrar(-numero)} / {multiplicador}")

    print(f"   {mostrar(potencia)} = {mostrar(valor)}")

    if valor <= 0:
        print("3. Una potencia nunca da cero ni un número negativo.")
        return "Sin solución"

    derecha = expand_log(log(valor), force=True) / log(base)

    print("3. Aplicamos logaritmo a los dos lados:")
    print(f"   {mostrar(exponente)} = {mostrar(derecha)}")
    print("4. Despejamos x")

    soluciones = solve(exponente - derecha, x)

    for solucion in soluciones:
        print(f"   x = {mostrar_solucion(solucion)}")

    return unir_soluciones(soluciones)


def resolver_logaritmo(ecuacion, texto):
    numero, parte_con_x = ecuacion.as_independent(x, as_Add=True)
    nombre = "ln"
    base = E

    if "log" in texto.lower():
        numero = numero * log(10)
        parte_con_x = expand(parte_con_x * log(10))
        nombre = "log"
        base = 10

    for termino in Add.make_args(parte_con_x):
        multiplicador, funcion = termino.as_independent(x, as_Add=False)

        if not multiplicador.is_integer or not isinstance(funcion, log):
            return None

    junto = logcombine(parte_con_x, force=True)

    if not isinstance(junto, log):
        return None

    adentro = junto.args[0]
    valor = -numero

    if nombre == "log":
        valor = valor / log(10)

    print(f"2. Juntamos los logaritmos: {nombre}({mostrar(adentro)}) = {mostrar(valor)}")
    print(f"3. Pasamos a potencia: {mostrar(adentro)} = {mostrar(base ** valor)}")
    print("4. Resolvemos y comprobamos en la ecuación original:")

    candidatas = solve(adentro - base ** valor, x)
    soluciones = comprobar(ecuacion, candidatas)
    return unir_soluciones(soluciones)


def resolver_compleja(izquierda, derecha, texto):
    ecuacion = izquierda - derecha

    if ecuacion.is_rational_function(x):
        return resolver_factorizando(izquierda, derecha)

    raices = []
    hay_exponente = False

    for potencia in ecuacion.atoms(Pow, exp):
        base, exponente = potencia.as_base_exp()

        if exponente.has(x):
            hay_exponente = True
        elif exponente == Rational(1, 2) and base.has(x):
            raices.append(potencia)

    hay_logaritmo = False

    for logaritmo in ecuacion.atoms(log):
        if logaritmo.has(x):
            hay_logaritmo = True

    solucion = None

    if hay_logaritmo:
        solucion = resolver_logaritmo(ecuacion, texto)
    elif hay_exponente:
        solucion = resolver_exponencial(ecuacion)
    elif len(raices) == 1:
        solucion = resolver_con_raiz(ecuacion, raices[0])

    if solucion is not None:
        return solucion

    print("2. Para esta ecuación solo se muestra el resultado.")
    return unir_soluciones(solve(ecuacion, x))


def resolver_ecuacion():
    while True:
        texto, izquierda, derecha = pedir_ecuacion()
        ecuacion = izquierda - derecha

        if "x" in texto.lower() and not ecuacion.has(y):
            break

        print("La ecuación debe tener x. Si tiene x e y, usa sistemas.")

    print("\nProcedimiento:")
    print(f"1. Ecuación: {texto}")

    grado = 0

    if ecuacion.is_polynomial(x):
        grado = degree(ecuacion, x)

    try:
        if not ecuacion.has(x) and expand(izquierda).coeff(x) != 0:
            solucion = resolver_lineal(izquierda, derecha)
        elif not ecuacion.has(x):
            print("2. Las x se cancelan al pasar de un lado al otro.")

            if ecuacion == 0:
                solucion = "Infinitas soluciones"
            else:
                solucion = "Sin solución"
        elif grado == 1:
            solucion = resolver_lineal(izquierda, derecha)
        elif grado == 2:
            solucion = resolver_cuadratica(izquierda, derecha)
        else:
            solucion = resolver_compleja(izquierda, derecha, texto)
    except Exception:
        print("No pude resolver esta ecuación.")
        return ""

    return guardar_en_historial(texto, solucion, "->")


def es_lineal(ecuacion):
    if not ecuacion.has(x) and not ecuacion.has(y):
        return False

    if not ecuacion.is_polynomial(x, y):
        return False

    return Poly(ecuacion, x, y).total_degree() == 1


def resolver_sistema():
    texto1, izquierda1, derecha1 = pedir_ecuacion()
    texto2, izquierda2, derecha2 = pedir_ecuacion()
    primera = izquierda1 - derecha1
    segunda = izquierda2 - derecha2

    if not es_lineal(primera) or not es_lineal(segunda):
        print("Las dos ecuaciones deben ser lineales, con x o y.")
        return ""

    if primera.has(y):
        letra = y
        otra = x
    else:
        letra = x
        otra = y

    despeje = solve(primera, letra)[0]
    reemplazo = expand(segunda.subs(letra, despeje))

    print("\nProcedimiento (sustitución):")
    print(f"1. De la primera despejamos {letra}: {letra} = {mostrar(despeje)}")
    print(f"2. En la segunda, donde hay {letra} ponemos ({mostrar(despeje)}):")

    numero = reemplazo.subs(otra, 0)
    con_letra = reemplazo - numero
    print(f"   {mostrar(con_letra)} = {mostrar(-numero)}")

    if reemplazo == 0:
        solucion = "Infinitas soluciones"
    elif not reemplazo.has(otra):
        solucion = "Sin solución"
    else:
        valor = solve(reemplazo, otra)[0]
        resultado = despeje.subs(otra, valor)
        multiplicador = con_letra.coeff(otra)
        print(f"3. Despejamos: {otra} = {-numero} / {multiplicador}")
        print(f"   {otra} = {valor}")
        print(f"4. Volvemos al paso 1: {letra} = {resultado}")
        solucion = f"{otra} = {valor}, {letra} = {resultado}"

    return guardar_en_historial(f"{texto1} ; {texto2}", solucion, "->")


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


def mostrar_historial():
    if len(historial) == 0:
        print("El historial está vacío.")
    else:
        print("\nHistorial:")
        
        for numero in range(len(historial)):
            print(f"{numero + 1}. {historial[numero]}")


def borrar_historial():
    historial.clear()

    archivo = open(archivo_historial, "w", encoding="utf-8")
    archivo.close()

    print("Historial borrado.")


def borrar_una_operacion():
    if len(historial) == 0:
        print("El historial está vacío.")
    else:
        mostrar_historial()

        numero = pedir_opcion(
            "Escribe el número de la operación que quieres borrar: ",
            1,
            len(historial),
        )

        historial.pop(numero - 1)

        archivo = open(archivo_historial, "w", encoding="utf-8")

        for operacion in historial:
            archivo.write(operacion + "\n")
        archivo.close()
        print("Operación borrada.")


def usar_calculadora():
    opcion = pedir_opcion(
        "\n¿Qué área quieres usar?"
        "\n1. Aritmética"
        "\n2. Geometría"
        "\n3. Ecuaciones"
        "\nOpción: ",
        1,
        3,
    )

    if opcion == 1:
        resultado = calculadora_aritmetica()
    elif opcion == 2:
        resultado = calculadora_geometrica()
    else:
        resultado = calculadora_ecuaciones()
    if resultado:
        print(resultado)


def menu():
    while True:
        opcion = pedir_opcion(
            "\n¿Qué quieres hacer?"
            "\n1. Usar calculadora"
            "\n2. Calcular promedio"
            "\n3. Ver historial"
            "\n4. Borrar todo el historial"
            "\n5. Borrar una operación del historial"
            "\n6. Salir"
            "\nOpción: ",
            1,
            6,
        )

        if opcion == 1:
            usar_calculadora()
        elif opcion == 2:
            print(calcular_promedio())
        elif opcion == 3:
            mostrar_historial()
        elif opcion == 4:
            borrar_historial()
        elif opcion == 5:
            borrar_una_operacion()
        else:
            print("Programa cerrado.")
            break


menu()
