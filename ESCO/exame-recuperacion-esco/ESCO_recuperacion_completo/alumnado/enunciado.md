# Examen estructuras de control (19/01/2027)


## 1. Contexto del proyecto real: «SmartLogistics»

SmartLogistics es una empresa dedicada al transporte y distribución de mercancías que dispone de diferentes centros logísticos repartidos por todo el territorio nacional.

Cada centro envía periódicamente información sobre los envíos realizados a un servidor central. Debido a errores de comunicación y de introducción de datos, algunos registros contienen información incompleta, valores incorrectos o formatos de datos no válidos.

Como desarrollador/a del equipo de software, se le encarga construir el **Módulo Central de Gestión, Tarificación y Procesamiento Robusto de Envíos**. El sistema deberá calcular costes de transporte, auditar registros, generar informes, analizar estructuras jerárquicas de almacenamiento y gestionar los posibles errores durante el procesamiento de los datos.

Los datos recibidos se representan inicialmente mediante una lista de diccionarios:

``` python
REGISTROS_ENVIOS = [
    {"id_envio": "ENV-101", "cliente": "PREMIUM",
     "servicio": "EXPRESS", "destino": "NACIONAL",
     "peso_kg": 12.5, "distancia_km": 150, "entregado": True},

    {"id_envio": "ENV-102", "cliente": "PARTICULAR",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": -5.0, "distancia_km": 80, "entregado": False},

    {"id_envio": "ENV-103", "cliente": "EMPRESA",
     "servicio": "ESTANDAR", "destino": "INTERNACIONAL",
     "peso_kg": 25.0, "distancia_km": 1200, "entregado": True},

    {"id_envio": "ENV-104", "cliente": "PARTICULAR",
     "servicio": "EXPRESS", "destino": "INTERNACIONAL",
     "peso_kg": 8.0, "distancia_km": 850, "entregado": False},

    {"id_envio": "CORRUPTO", "cliente": "DESCONOCIDO"},

    {"id_envio": "ENV-105", "cliente": "PREMIUM",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": 18.0, "distancia_km": 90, "entregado": True},

    {"id_envio": "ENV-106", "cliente": "EMPRESA",
     "servicio": "EXPRESS", "destino": "NACIONAL",
     "peso_kg": 25.0, "distancia_km": 180, "entregado": False},

    {"id_envio": "ENV-107", "cliente": "PARTICULAR",
     "servicio": "ESTANDAR", "destino": "NACIONAL",
     "peso_kg": 10.0, "distancia_km": 180, "entregado": True}
]
```

## 2. Enunciado del examen (5 apartados)

### Apartado 1. Tarificación y estructuras condicionales (1,75 puntos)

El coste de transporte de cada envío depende del tipo de servicio contratado, del destino, del peso de la mercancía y del tipo de cliente.

**Se pide:**

1. **Función de tarificación (`calcular_tarifa(servicio, destino)`).** Implemente una función que utilice la estructura de selección múltiple `match-case` con patrones de tuplas para determinar la tarifa por kilogramo según la siguiente tabla:

    | Servicio | Destino | Tarifa base |
    |---|---|---:|
    | EXPRESS | NACIONAL | 2,50 €/kg |
    | EXPRESS | INTERNACIONAL | 4,00 €/kg |
    | ESTANDAR | NACIONAL | 1,50 €/kg |
    | ESTANDAR | INTERNACIONAL | 2,50 €/kg |

    Para cualquier otra combinación de servicio y destino, la función devolverá `None`.

2. **Función de cálculo del coste final (`calcular_coste_envio(servicio, destino, peso_kg, cliente)`).** La función deberá:

    - Llamar a la función anterior para obtener la tarifa correspondiente. Si esta devuelve `None`, devolverá también `None`.
    - Calcular el coste base multiplicando la tarifa por el peso de la mercancía.
    - Si el peso es superior a 20 kg, aplicar un recargo del 10 % mediante una sentencia `if`.
    - Utilizar un operador ternario para aplicar un descuento del 15 % sobre el importe resultante si el cliente es de tipo `PREMIUM` o `EMPRESA`.
    - Devolver el coste final del envío.

---

### Apartado 2. Procesamiento de datos mediante bucles y comprensiones (2,25 puntos)

Antes de analizar los envíos, el sistema debe eliminar los registros incompletos o incorrectos y extraer diferentes estructuras de datos para el departamento de logística.

**Se pide:**

1. **Filtrado mediante List Comprehension.** Cree una lista denominada `envios_validos` que conserve únicamente los diccionarios que cumplan todas las condiciones siguientes:

    - Contienen las claves `id_envio`, `peso_kg`, `distancia_km` y `entregado`.
    - El peso es mayor que cero.
    - La distancia es mayor que cero.


2. **Extracción mediante Set y Dict Comprehensions.** A partir de los envíos válidos:

    - Genere un conjunto mediante Set Comprehension denominado `destinos_pendientes` que contenga los tipos de destino de los envíos que todavía no han sido entregados.
    - Genere un diccionario mediante Dict Comprehension denominado `resumen_pesos`, cuyas claves sean los identificadores de los envíos y cuyos valores sean los pesos de las mercancías, incluyendo únicamente los envíos cuyo peso sea igual o superior a 15 kg.

    Todo lo solicitado en los puntos 1 y 2 deberá estar incluido en una función denominada `auditar_envios(registros)`, que devuelva la lista, el conjunto y el diccionario creados, en ese orden.

3. **Búsqueda mediante un bucle `while`.** Implemente la función `buscar_primer_pendiente(envios_validos)`, que recorra la lista mediante un bucle `while` hasta encontrar el primer envío que cumpla ambas condiciones:

    - No ha sido entregado.
    - Su distancia es superior a 200 km.

    La función devolverá el identificador del primer envío encontrado y finalizará la búsqueda. Si no existe ninguno, devolverá `None`.

---

### Apartado 3. Funciones con argumentos variables y transformaciones avanzadas (2 puntos)

El departamento de logística necesita generar informes personalizados y transformar los datos sin modificar las estructuras originales de la aplicación.

**Se pide:**

1. **Función con número variable de argumentos.** Diseñe la función `generar_informe_envios(titulo, *envios, **configuraciones)`.

    La función deberá aceptar un título posicional obligatorio, un número indeterminado de envíos válidos mediante `*args` y parámetros de configuración opcionales mediante `**kwargs` (por ejemplo, `centro="Lugo"` o `responsable="Ana"`).

    Deberá devolver una cadena formateada mediante f-strings que incluya:

    - El título del informe.
    - El número total de envíos recibidos.
    - El peso total de las mercancías.
    - El peso medio de las mercancías.
    - Los parámetros de configuración opcionales recibidos.

    Si no se recibe ningún envío, el peso medio será cero. La función no deberá modificar los datos originales.


2. **Transformación y ordenación mediante funciones lambda.** Cree una función denominada `analizar_envios(envios_validos)` que realice las siguientes operaciones utilizando funciones lambda:

    - **Transformación mediante `map()`:** obtenga una lista con los pesos de las mercancías expresados en gramos.
    - **Ordenación multicriterio mediante `sorted()`:** ordene los envíos válidos en orden descendente por distancia recorrida y, en caso de empate, en orden ascendente por peso de la mercancía.

    La función devolverá las dos listas generadas, en ese orden, sin modificar la lista original.

---

### Apartado 4. Análisis de estructuras anidadas mediante recursividad (2 puntos)

Los almacenes de SmartLogistics se organizan mediante una estructura jerárquica de zonas, secciones y subsecciones. Cada valor numérico representa el peso de una mercancía almacenada. Las listas anidadas representan agrupaciones de mercancías que pueden contener otras agrupaciones a diferentes niveles de profundidad.

Se proporciona la siguiente estructura:

``` python
ALMACEN = [
    12.5,
    [25.0, 8.0, [32.0, 15.0]],
    [18.0, [45.0, [5.0, 22.0]]],
    [],
    10.0
]
```

**Se pide:**

1. **Implementación de una función recursiva de recuento con condición.** Escriba la función `contar_mercancias_pesadas(estructura, peso_minimo)`, que recorra recursivamente toda la estructura anidada y devuelva el número total de mercancías cuyo peso sea igual o superior al peso mínimo recibido como parámetro.

    No se podrán utilizar bucles `for`, `while` ni comprensiones para recorrer la estructura.

    Ejemplo:

    ``` python
    contar_mercancias_pesadas(ALMACEN, 20)
    ```


2. **Análisis de los componentes recursivos.** Identifique y comente en el código:

    - Los casos base que permiten finalizar la recursividad.
    - El paso recursivo que permite recorrer las listas anidadas.


---

### Apartado 5. Gestión jerárquica de excepciones y código robusto (2 puntos)

Algunos centros logísticos utilizan sistemas antiguos que envían valores numéricos como cadenas de texto. Además, determinados registros pueden contener información incompleta o valores que incumplen las reglas establecidas por la empresa.

Para este apartado se proporciona un lote de registros independiente:

``` python
LOTE_REGISTROS = [
    {"id_envio": "ENV-201", "peso_kg": "12.5",
     "distancia_km": "150"},
    {"id_envio": "ENV-202", "peso_kg": "error",
     "distancia_km": "80"},
    {"id_envio": "ENV-203", "peso_kg": "-5",
     "distancia_km": "320"},
    {"id_envio": "ENV-204", "peso_kg": "18.5"},
    {"id_envio": "ENV-205", "peso_kg": None,
     "distancia_km": "90"},
    {"id_envio": "ENV-206", "peso_kg": "25",
     "distancia_km": "0"},
    {"id_envio": "ENV-207", "peso_kg": "20",
     "distancia_km": "450"}
]
```

**Se pide:**

1. **Jerarquía de excepciones personalizadas.** Defina las siguientes clases:

    - `SmartLogisticsError(Exception)`: excepción base para todos los errores de la aplicación.
    - `DatosInvalidosError(SmartLogisticsError)`: se lanzará cuando un registro carezca de campos obligatorios o no sea posible convertir sus valores numéricos.
    - `EnvioFueraDeRangoError(SmartLogisticsError)`: se lanzará cuando los valores numéricos incumplan las reglas de negocio.

2. **Procesamiento individual mediante `raise ... from ...` y `assert`.** Implemente la función `procesar_registro_individual(registro)`, que deberá:

    - Acceder a los campos obligatorios `id_envio`, `peso_kg` y `distancia_km`.
    - Convertir los valores de `peso_kg` y `distancia_km` mediante `float()`.
    - Si durante el acceso a los campos o la conversión se produce una excepción `KeyError`, `ValueError` o `TypeError`, capturarla y lanzar una excepción `DatosInvalidosError` mediante `raise ... from ...`.
    - Utilizar `assert` para comprobar que, después de la conversión, el peso es de tipo `float`, como comprobación interna.
    - Si el peso o la distancia son menores o iguales a cero, lanzar una excepción `EnvioFueraDeRangoError` con un mensaje explicativo.
    - Si el registro es correcto, devolver el peso convertido.

3. **Procesamiento de un lote mediante `try-except-else-finally`.** Implemente la función `procesar_lote_envios(lote_registros)`, que recorra todos los registros mediante un bucle `for` y utilice la estructura completa de gestión de excepciones:

    - `try`: llamar a la función `procesar_registro_individual()`.
    - `except`: capturar de forma jerárquica las excepciones específicas `DatosInvalidosError` y `EnvioFueraDeRangoError`, mostrando un mensaje explicativo. A continuación, incluir un bloque `except SmartLogisticsError` como último recurso para los errores propios de la aplicación.
    - `else`: incrementar el contador de registros procesados correctamente y acumular el peso de las mercancías válidas.
    - `finally`: mostrar un mensaje indicando que ha finalizado el procesamiento del registro actual, independientemente de si se ha producido algún error.

    Al finalizar el procesamiento, la función devolverá el número de registros procesados correctamente y el peso total de las mercancías válidas, en ese orden.

---

**FIN DEL EXAMEN**
