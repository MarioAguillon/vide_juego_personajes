# principal.py

import base_datos
import armaduras
import armas
import vehiculos


def elegir_personaje():
    print("\n--- Elige tu personaje ---")
    lista_personajes = list(base_datos.personajes.keys())

    for i, personaje in enumerate(lista_personajes, start=1):
        print(f"{i}. {base_datos.personajes[personaje]['nombre']}")

    opcion = input("Selecciona un número: ")
    indice = int(opcion) - 1
    clave_personaje = lista_personajes[indice]

    return base_datos.personajes[clave_personaje]


def elegir_armadura():
    print("\n--- Elige tu armadura ---")
    lista_armaduras = list(armaduras.armaduras.keys())

    for i, armadura in enumerate(lista_armaduras, start=1):
        print(f"{i}. {armaduras.armaduras[armadura]['nombre']}")

    opcion = input("Selecciona un número: ")
    indice = int(opcion) - 1
    clave_armadura = lista_armaduras[indice]

    return armaduras.armaduras[clave_armadura]


def elegir_arma():
    print("\n--- Elige tu arma ---")
    lista_armas = list(armas.armas.keys())

    for i, arma in enumerate(lista_armas, start=1):
        print(f"{i}. {armas.armas[arma]['nombre']}")

    opcion = input("Selecciona un número: ")
    indice = int(opcion) - 1
    clave_arma = lista_armas[indice]

    return armas.armas[clave_arma]


def elegir_vehiculo():
    print("\n--- Elige tu vehículo ---")
    lista_vehiculos = list(vehiculos.vehiculos.keys())

    for i, vehiculo in enumerate(lista_vehiculos, start=1):
        print(f"{i}. {vehiculos.vehiculos[vehiculo]['nombre']}")

    opcion = input("Selecciona un número: ")
    indice = int(opcion) - 1
    clave_vehiculo = lista_vehiculos[indice]

    return vehiculos.vehiculos[clave_vehiculo]


def main():
    print("=== BIENVENIDO AL CREADOR DE PERSONAJES ===")

    # Paso 1: elegir personaje
    personaje_elegido = elegir_personaje()

    # Paso 2: elegir armadura
    armadura_elegida = elegir_armadura()

    # Paso 3: elegir arma
    arma_elegida = elegir_arma()

    # Paso 4: elegir vehículo
    vehiculo_elegido = elegir_vehiculo()

    # Resultado final
    print("\n=== PERSONAJE COMPLETO ===")
    print("Personaje:", personaje_elegido)
    print("Armadura:", armadura_elegida)
    print("Arma:", arma_elegida)
    print("Vehículo:", vehiculo_elegido)


if __name__ == "__main__":
    main()
