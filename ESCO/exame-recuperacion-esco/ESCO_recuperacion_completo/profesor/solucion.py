"""Solución de referencia. Python 3.10 o posterior."""
from datos import REGISTROS_ENVIOS, ALMACEN, LOTE_REGISTROS

# Apartado 1

def calcular_tarifa(servicio, destino):
    match (servicio, destino):
        case ("EXPRESS", "NACIONAL"):
            return 2.50
        case ("EXPRESS", "INTERNACIONAL"):
            return 4.00
        case ("ESTANDAR", "NACIONAL"):
            return 1.50
        case ("ESTANDAR", "INTERNACIONAL"):
            return 2.50
        case _:
            return None


def calcular_coste_envio(servicio, destino, peso_kg, cliente):
    tarifa = calcular_tarifa(servicio, destino)
    if tarifa is None:
        return None
    coste = tarifa * peso_kg
    if peso_kg > 20:
        coste *= 1.10
    return coste * 0.85 if cliente in ("PREMIUM", "EMPRESA") else coste


# Apartado 2

def auditar_envios(registros):
    # Comprobar las claves antes de acceder a los valores (cortocircuito).
    envios_validos = [r for r in registros
                     if "id_envio" in r and "peso_kg" in r
                     and "distancia_km" in r and "entregado" in r
                     and r["peso_kg"] > 0 and r["distancia_km"] > 0]
    destinos_pendientes = {r["destino"] for r in envios_validos
                           if not r["entregado"]}
    resumen_pesos = {r["id_envio"]: r["peso_kg"] for r in envios_validos
                    if r["peso_kg"] >= 15}
    return envios_validos, destinos_pendientes, resumen_pesos


def buscar_primer_pendiente(envios_validos):
    i = 0
    while i < len(envios_validos):
        envio = envios_validos[i]
        if not envio["entregado"] and envio["distancia_km"] > 200:
            return envio["id_envio"]
        i += 1
    return None


# Apartado 3

def generar_informe_envios(titulo, *envios, **configuraciones):
    numero = len(envios)
    total = sum(e["peso_kg"] for e in envios)
    media = total / numero if numero else 0
    informe = (f"{titulo}\nNúmero de envíos: {numero}\n"
               f"Peso total: {total:.2f} kg\nPeso medio: {media:.2f} kg")
    for clave, valor in configuraciones.items():
        informe += f"\n{clave}: {valor}"
    return informe


def analizar_envios(envios_validos):
    pesos_gramos = list(map(lambda e: e["peso_kg"] * 1000, envios_validos))
    # Negar la distancia permite orden descendente solo en ese criterio.
    ordenados = sorted(envios_validos,
                       key=lambda e: (-e["distancia_km"], e["peso_kg"]))
    return pesos_gramos, ordenados


# Apartado 4

def contar_mercancias_pesadas(estructura, peso_minimo):
    # Caso base 1: un número representa una única mercancía.
    if isinstance(estructura, (int, float)):
        return 1 if estructura >= peso_minimo else 0
    # Caso base 2: una lista vacía no contiene mercancías.
    if not estructura:
        return 0
    # Paso recursivo: procesar el primer elemento y el resto de la lista.
    # La suma combina los recuentos parciales sin bucles ni comprensiones.
    return (contar_mercancias_pesadas(estructura[0], peso_minimo)
            + contar_mercancias_pesadas(estructura[1:], peso_minimo))

# Si no se alcanza un caso base, se acumulan llamadas pendientes en la pila.
# Al superar el límite de profundidad, Python lanza RecursionError.


# Apartado 5
class SmartLogisticsError(Exception):
    pass


class DatosInvalidosError(SmartLogisticsError):
    pass


class EnvioFueraDeRangoError(SmartLogisticsError):
    pass


def procesar_registro_individual(registro):
    try:
        identificador = registro["id_envio"]
        peso = float(registro["peso_kg"])
        distancia = float(registro["distancia_km"])
    except (KeyError, ValueError, TypeError) as err:
        raise DatosInvalidosError(f"Registro incorrecto: {err}") from err
    # Aserción de una condición interna, no validación de datos externos.
    assert isinstance(peso, float)
    if peso <= 0 or distancia <= 0:
        raise EnvioFueraDeRangoError(
            f"{identificador}: peso y distancia deben ser mayores que cero")
    return peso


def procesar_lote_envios(lote_registros):
    correctos = 0
    peso_total = 0.0
    for registro in lote_registros:
        try:
            peso = procesar_registro_individual(registro)
        except DatosInvalidosError as err:
            print(f"Datos inválidos: {err}")
        except EnvioFueraDeRangoError as err:
            print(f"Fuera de rango: {err}")
        except SmartLogisticsError as err:
            print(f"Error de la aplicación: {err}")
        else:
            correctos += 1
            peso_total += peso
        finally:
            print("Procesamiento del registro finalizado.")
    return correctos, peso_total


if __name__ == "__main__":
    print("APARTADO 1")
    print(calcular_coste_envio("EXPRESS", "NACIONAL", 25, "EMPRESA"))
    print("\nAPARTADO 2")
    validos, destinos, resumen = auditar_envios(REGISTROS_ENVIOS)
    print([e["id_envio"] for e in validos], sorted(destinos), resumen)
    print(buscar_primer_pendiente(validos))
    print("\nAPARTADO 3")
    print(generar_informe_envios("Informe diario", *validos, centro="Lugo", responsable="Ana"))
    gramos, ordenados = analizar_envios(validos)
    print(gramos)
    print([e["id_envio"] for e in ordenados])
    print("\nAPARTADO 4")
    print(contar_mercancias_pesadas(ALMACEN, 20))
    print("\nAPARTADO 5")
    print(procesar_lote_envios(LOTE_REGISTROS))
