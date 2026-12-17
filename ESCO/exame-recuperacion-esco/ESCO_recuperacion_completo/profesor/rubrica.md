# Rúbrica de corrección — Recuperación de Estructuras de control (5099)

SmartLogistics · Puntuación máxima: 10 puntos

## Criterios de puntuación

| Apartado | Indicador observable | Puntos | CE del BOE relacionados |
|---|---|---:|---|
| 1 | `match-case` con tuplas, cuatro tarifas y caso desconocido | 0,75 | 1f, 2f, 2i |
| 1 | Reutilización de la función, coste base, control de `None` y recargo | 0,50 | 2d, 2f, 4c |
| 1 | Ternario, descuento y retorno correcto | 0,50 | 2h, 2i |
| | Subtotal | **1,75** | |
| 2 | List Comprehension: claves comprobadas antes de acceder (0,35), condiciones numéricas (0,25), lista correcta (0,15) | 0,75 | 2f, 3d, 3f |
| 2 | Set Comprehension: destinos pendientes sin duplicados | 0,50 | 3d, 3f |
| 2 | Dict Comprehension: identificador, peso y umbral inclusivo | 0,50 | 3d, 3f |
| 2 | Búsqueda `while`: control del índice y fin (0,20), condiciones (0,20), retorno del primero o None (0,10) | 0,50 | 3e, 3f |
| | Subtotal | **2,25** | |
| 3 | Firma con título, `*args`, `**kwargs` y tratamiento de configuración | 0,50 | 4c |
| 3 | Número, total y media (0,30), lista vacía (0,10), f-strings y retorno (0,10) | 0,50 | 4b, 4c |
| 3 | `map` con lambda (0,25), conversión a gramos y lista (0,25) | 0,50 | 4b, 4d |
| 3 | `sorted` con lambda (0,20), distancia descendente (0,15), desempate por peso ascendente (0,15) | 0,50 | 4b, 4d |
| | Subtotal | **2,00** | |
| 4 | Casos base: valor numérico (0,25), lista vacía (0,25) | 0,50 | 4e |
| 4 | Recorrido recursivo completo sin bucles ni comprensiones (0,60), explicación del paso (0,15) | 0,75 | 4e |
| 4 | Umbral inclusivo (0,20), acumulación y resultado (0,20), comentario de acumulación (0,10) | 0,50 | 2f, 4e |
| 4 | Explicación de la pila y ausencia de progreso (0,15), `RecursionError` (0,10) | 0,25 | 4e, 5a |
| | Subtotal | **2,00** | |
| 5 | Excepción base (0,20) y dos subclases (0,15 cada una) | 0,50 | 5b, 5f |
| 5 | Acceso y conversión (0,15), captura de tres tipos (0,15), encadenamiento (0,20) | 0,50 | 5b, 5c, 5d |
| 5 | `assert` interno (0,05), validación de rango y `raise` (0,15), retorno de peso (0,05) | 0,25 | 5b, 5f |
| 5 | Bucle y llamada (0,15), captura jerárquica y mensajes (0,20), else con acumuladores (0,20), finally (0,10), retorno ordenado (0,10) | 0,75 | 3e, 5b, 5c, 5d, 5f |
| | Subtotal | **2,00** | |
| | TOTAL | **10,00** | |

## Orientaciones para corregir

- Conceder puntuación parcial por cada indicador logrado. No aplicar descuentos adicionales globales por errores ya valorados.
- Un fallo menor de sintaxis o formato no debe anular un apartado si la lógica es correcta y se puede identificar de forma inequívoca; descontar únicamente la parte afectada.
- Si un apartado depende de una función previa incorrecta, probarlo con datos válidos de referencia y evaluar su propia lógica.
- Aceptar soluciones equivalentes, siempre que respeten las técnicas obligatorias del enunciado. Si una técnica exigida se sustituye por otra, valorar la lógica correcta pero no conceder la parte correspondiente a la técnica omitida.
- En el apartado 2, valorar también el retorno de las tres estructuras en el orden exigido dentro del crédito de cada comprensión; en el apartado 3, valorar el retorno de las dos listas y la no modificación de los datos dentro del crédito de las operaciones afectadas. No duplicar penalizaciones.
- No exigir un formato literal para el informe o los mensajes de excepción. No exigir redondear los costes: usar tolerancia numérica para comparar floats.
- No exigir pruebas unitarias, menú, anotaciones de tipos, clases adicionales, ficheros de log ni validaciones que no figuran en el enunciado.
- Las pruebas incluidas son para verificar la solución de referencia. Para corregir otras entregas, adaptar las comprobaciones de textos y los nombres de módulos si procede; inspeccionar manualmente las técnicas exigidas.

## Correspondencia curricular

Referencia: Real Decreto 566/2024, de 18 de junio, anexo I, módulo 5099, páginas 71580–71581 del BOE (BOE-A-2024-12503). La numeración 2h significa RA2, criterio h, etc.

| RA | Evidencias en el examen |
|---|---|
| RA1. Identifica las estructuras de control relacionándolas con aplicaciones reales | Selección, secuencia y repetición en los apartados 1, 2 y 5. |
| RA2. Reconoce las sentencias condicionales aplicándolas a problemas de toma de decisiones | Selección múltiple, ternario y condiciones en 1, 2, 4 y 5. |
| RA3. Utiliza sentencias iterativas analizando las necesidades del código | Comprensiones, while y for en 2 y 5. |
| RA4. Aplica funciones de distintos tipos mejorando la eficiencia | Funciones propias, built-in, lambda y recursividad en 1–4. |
| RA5. Crea arquitectura de código eficiente y escribe código robusto | Captura, jerarquía, encadenamiento y validación en 5. |

Esta vinculación es una propuesta docente de corrección, no una acreditación de todos los CE del currículo. No se evalúa expresamente, por ejemplo, la elaboración de diagramas de flujo (1b) o el proceso de depuración de excepciones (5e). Tampoco se asignan ponderaciones oficiales a los RA, al no haberse facilitado la programación didáctica.
