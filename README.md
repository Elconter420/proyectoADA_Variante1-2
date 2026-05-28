# Motor de consultas sobre datos comprimidos por rangos

Descripción

Este proyecto implementa un "motor de consultas" sobre datos comprimidos por rangos.
Los intervalos se almacenan en un treap (estructura equilibrada) y se soportan
consultas como VALUE, SUM, UPDATE, FREQUENCY, MAX_RANGE, MIN_RANGE, DECOMPRESS,
COUNT_RANGES y MERGE.

Requisitos

- Python 3.8+ (probado con Python 3.14). No hay dependencias externas.

Archivos principales

- `main.py`: programa principal que lee `entrada.txt`, procesa las consultas y escribe `salida.txt`.
- `treap.py`: implementación del treap y utilidades para dividir/mezclar nodos.
- `operations.py`: funciones que implementan las operaciones sobre los intervalos.
- `hash_map.py`: implementación simple de un contador (frecuencias) usado por el programa.

Formato de `entrada.txt`

1. Primera línea: entero `N` = número de intervalos iniciales.
2. Siguientes `N` líneas: cada una contiene `v l r` (valor `v`, inicio `l`, fin `r`).
   Los intervalos se consideran cerrados `[l, r]`.
3. Línea siguiente: entero `Q` = número de consultas.
4. Siguientes `Q` líneas: cada línea es una consulta con el formato:
   - `VALUE pos`
   - `SUM L R`
   - `UPDATE L R val`
   - `FREQUENCY val`
   - `MAX_RANGE L R`
   - `MIN_RANGE L R`
   - `DECOMPRESS L R`
   - `COUNT_RANGES`
   - `MERGE`

Ejemplo de `entrada.txt` (incluido en el repositorio):

```
3
5 1 3
2 4 5
5 6 6
9
VALUE 2
SUM 1 6
FREQUENCY 5
UPDATE 2 4 7
DECOMPRESS 1 6
MAX_RANGE 1 6
MIN_RANGE 1 6
COUNT_RANGES
MERGE
```

Ejecución

Abrir una terminal en la carpeta del proyecto (donde están `main.py` y `entrada.txt`) y ejecutar:

En Windows (ruta de Python detectada en este entorno):

```
c:/python314/python.exe main.py
```

O de forma genérica (si `python` apunta al intérprete adecuado):

```
python main.py
```

Salida

El programa leerá `entrada.txt` y generará `salida.txt` con una línea por cada
consulta procesada. Ejemplo (generado por el ejemplo anterior):

```
VALUE 2 = 5
SUM 1 6 = 24
FREQUENCY 5 = 4
UPDATE 2 4 7 = OK
DECOMPRESS 1 6 = 5 7 7 7 2 5
MAX_RANGE 1 6 = 7
MIN_RANGE 1 6 = 2
COUNT_RANGES = 4
MERGE = OK
```

Notas y recomendaciones

- El directorio de trabajo debe contener `entrada.txt` antes de ejecutar `main.py`.
- Si deseas probar otros escenarios, modifica `entrada.txt` o crea varios archivos
  y ejecuta `main.py` en la carpeta correspondiente.


