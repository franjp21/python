from sympy import Add, E, Poly, Pow, Rational, Symbol, degree, exp, expand
from sympy import expand_log, factor, factor_list, factorial, log, logcombine
from sympy import pi as pi_sympy, root, solve, sqrt as sqrt_sympy, together
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy.parsing.sympy_parser import implicit_multiplication_application
from sympy.parsing.sympy_parser import convert_xor, rationalize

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