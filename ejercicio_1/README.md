# Ejercicio 1 – Python + APIs + CSV

## Descripción
Este ejercicio implementa un script en **Python** que consume dos APIs públicas,
relaciona la información de usuarios y posts, aplica un **filtro configurable**
sobre los títulos de los posts y genera un **reporte en formato CSV**.

APIs utilizadas:
- https://jsonplaceholder.typicode.com/users
- https://jsonplaceholder.typicode.com/posts

El objetivo es demostrar consumo de APIs, manejo de errores básicos,
procesamiento de datos y generación de archivos estructurados.

---

## Funcionalidad principal

El script realiza los siguientes pasos:

1. Consume la API de usuarios y la API de posts
2. Relaciona los posts con su respectivo usuario
3. Filtra los posts según palabras clave definidas
4. Genera un archivo CSV con la información consolidada

---

## Lógica de filtrado

El filtrado se realiza sobre el **título del post**, utilizando palabras clave
configurables en el script:

```python
KEYWORDS = ["qui", "et", "ea"]
```

Existen dos modos de filtrado:

- **Modo 0**: coincidencia por cadena  
  - Ejemplo: `"qui"` coincide con `"quia"`

- **Modo 1**: coincidencia por palabra exacta  
  - Ejemplo: `"qui"` coincide solo si es una palabra independiente

El modo se controla mediante la variable:

```python
FILTER_MODE = 1
```

---

## Manejo de errores

El script incluye:
- Reintentos simples al consumir las APIs
- Control de errores de red y timeout
- Finalización controlada si no se obtienen datos
- Mensajes informativos en consola

---

## Ejecución

### Requisitos
- Python 3.8+
- Librerías estándar:
  - requests
  - csv
  - re
  - sys
  - time

### Ejecución
Desde la carpeta del ejercicio:

```bash
python script.py
```

---

## Salida generada

El script genera el archivo:

```text
reporte_posts.csv
```

Con las siguientes columnas:

- user_id
- user_name
- company_name
- post_id
- post_title
- post_body

Al finalizar, se muestra en consola:
- Nombre del archivo generado
- Cantidad de registros
- Modo de filtrado utilizado


