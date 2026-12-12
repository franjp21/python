from funciones_para_trabajar_con_ecuaciones import *


from sympy import Add, E, Poly, Pow, Rational, Symbol, degree, exp, expand
from sympy import expand_log, factor, factor_list, factorial, log, logcombine
from sympy import pi as pi_sympy, root, solve, sqrt as sqrt_sympy, together
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy.parsing.sympy_parser import implicit_multiplication_application
from sympy.parsing.sympy_parser import convert_xor, rationalize

x = Symbol("x")
y = Symbol("y")


#ecuaciones lineares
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

#ecuaciones cuadraticas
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

#funciones para hacer que edcuaciones que no se puedan hacer, se puedan
#factorizar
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

#raiz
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

#exponencial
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

#logaritmos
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

#ecuaciones complejas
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
