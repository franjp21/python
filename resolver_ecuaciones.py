from funciones_para_la_calculadora import guardar_en_historial 
from ecuaciones import *
from funciones_para_trabajar_con_ecuaciones import *

#resolviendo ecuacion y guardandola en el historial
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

#viendo si es lineal
def es_lineal(ecuacion):
    if not ecuacion.has(x) and not ecuacion.has(y):
        return False

    if not ecuacion.is_polynomial(x, y):
        return False

    return Poly(ecuacion, x, y).total_degree() == 1

#resolver sistemas 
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

