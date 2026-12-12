import os

#historial

archivo_historial = "historial.txt"
historial = []


def guardar_en_historial(operacion, resultado, separador="="):
    resultado = quitar_decimal(resultado)
    linea = f"{operacion} {separador} {resultado}"
    historial.append(linea)

    archivo = open(archivo_historial, "a", encoding="utf-8")
    archivo.write(linea + "\n")
    archivo.close()

    return f"\nResultado: {resultado}"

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



#funciones para trabajar con numeros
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


