# Guía de corrección y resultados esperados

## Ejecución

En la carpeta profesor, con Python 3.10 o posterior:

```bash
python solucion.py
python -m unittest -v
```

No se necesitan paquetes externos. Se han ejecutado ambos comandos con Python 3.13 y las nueve pruebas han pasado. Los archivos de resultados contienen la salida real.

## Apartado 1

Tarifas: EXPRESS/NACIONAL 2,50; EXPRESS/INTERNACIONAL 4,00; ESTANDAR/NACIONAL 1,50; ESTANDAR/INTERNACIONAL 2,50. Cualquier otra combinación: None.

Ejemplo: EXPRESS/NACIONAL, 25 kg, EMPRESA: 25 × 2,50 × 1,10 × 0,85 = 58,4375 €. Para 20 kg no hay recargo. El descuento se aplica al importe posterior al recargo.

## Apartado 2

- Válidos en orden: ENV-101, ENV-103, ENV-104, ENV-105, ENV-106, ENV-107.
- Destinos pendientes: NACIONAL e INTERNACIONAL (el orden de un conjunto no importa).
- Resumen: ENV-103: 25.0, ENV-105: 18.0, ENV-106: 25.0.
- Primer pendiente con distancia superior a 200: ENV-104.
- ENV-102 se descarta por peso negativo y CORRUPTO por falta de claves.

## Apartado 3

- Número de envíos: 6. Peso total: 98,5 kg. Media: 98,5 / 6 = 16,416666... kg.
- Gramos: [12500, 25000, 8000, 18000, 25000, 10000].
- Orden: ENV-103, ENV-104, ENV-107, ENV-106, ENV-101, ENV-105.
- ENV-107 precede a ENV-106 porque ambos recorren 180 km y el primero pesa menos.
- Para cero envíos, total y media son cero.

## Apartado 4

Con umbral 20 kg se cuentan 25, 32, 45 y 22: resultado 4. Con umbral 45: 1. Con umbral 46: 0. Una lista vacía devuelve 0. Un valor numérico directo devuelve 1 o 0 según el umbral. La solución separa primer elemento y resto, acumulando los recuentos con suma de los retornos recursivos.

## Apartado 5

| Registro | Resultado |
|---|---|
| ENV-201 | Válido: 12,5 kg |
| ENV-202 | DatosInvalidosError, causa ValueError |
| ENV-203 | EnvioFueraDeRangoError, peso negativo |
| ENV-204 | DatosInvalidosError, causa KeyError |
| ENV-205 | DatosInvalidosError, causa TypeError |
| ENV-206 | EnvioFueraDeRangoError, distancia cero |
| ENV-207 | Válido: 20 kg |

Retorno final: `(2, 32.5)`. Deben aparecer siete mensajes de finalización.

## Alcance y decisiones

El enunciado se conserva byte a byte. El fichero de datos contiene exactamente las tres estructuras facilitadas, sin respuestas ni plantillas de funciones. Se propone un único fichero de resolución para facilitar la corrección; no es una exigencia de entrega. No se han fijado duración ni normas de entrega.

La solución sigue el contrato de datos del enunciado; no amplía las validaciones a valores especiales como NaN/infinito, tipos arbitrarios en la auditoría o identificadores vacíos. `assert` comprueba una condición interna después de float(), no se usa como validación crítica. Los casos de prueba se mantienen dentro de las condiciones exigidas. Las pruebas no sustituyen la revisión manual de las estructuras obligatorias y los comentarios.
