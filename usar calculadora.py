#conectando los anteriores modulos

from resolver_ecuaciones import *
from ecuaciones import *
from funciones_para_la_calculadora import *
from funciones_para_trabajar_con_ecuaciones import *
from funcion_de_calculadora_artmerica_geometria_y_ecuaciones import *

#conectando modulos 

import os
from math import pi

from sympy import Add, E, Poly, Pow, Rational, Symbol, degree, exp, expand
from sympy import expand_log, factor, factor_list, factorial, log, logcombine
from sympy import pi as pi_sympy, root, solve, sqrt as sqrt_sympy, together
from sympy.parsing.sympy_parser import parse_expr, standard_transformations
from sympy.parsing.sympy_parser import implicit_multiplication_application
from sympy.parsing.sympy_parser import convert_xor, rationalize

#--------------------------------------------------------------------------------------------------------------------------------------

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