## Autor
Fernando Vela

---

# EJERCICIO 2 – Automatización

## Objetivo
Diseñar un flujo de automatización tipo **n8n** que se ejecute **una vez al día** y:

1. Lea un archivo CSV generado por un script Python  
2. Cuente el número de filas  
3. Envíe una notificación si el número de filas es mayor a 10  

---

## Arquitectura General

- **Orquestador:** n8n  
- **Fuente de datos:** CSV generado por proceso batch en Python  
- **Destino de alertas:** Slack o Email corporativo  

---

## Flujo de Automatización

### 1. Trigger (Disparador)

**Herramienta:** `Cron Trigger (n8n)`

- Configuración: ejecución diaria (ej. 08:00 AM)
- Justificación:
  - El CSV se genera de forma periódica
  - Cron es estable, predecible y estándar en automatización
  - Evita ejecución innecesaria o polling constante

---

### 2. Lectura del archivo CSV

**Herramientas posibles:**
- `Read Binary File (n8n)` → si el archivo está en filesystem
- `Google Drive / S3 Node` → si está en almacenamiento cloud

**Acción:**
- Leer el archivo `reporte_posts.csv`
- Convertir el contenido a JSON usando:
  - `Spreadsheet File → Read`

**Justificación:**
- n8n opera mejor con datos estructurados (JSON)
- Separar lectura y parsing facilita el manejo de errores

---

### 3. Conteo de filas

**Herramienta:** `Function Node (n8n)`

**Responsabilidad:**
- Contar el número total de registros
- Excluir encabezados
- Guardar el resultado como `row_count`

**Justificación:**
- Function Node permite lógica simple y explícita
- Evita dependencias innecesarias para operaciones básicas

---

### 4. Condición lógica

**Herramienta:** `IF Node (n8n)`

**Condición evaluada:**
row_count > 10

**Ramas del flujo:**
- TRUE → enviar notificación
- FALSE → finalizar flujo sin acción

---

### 5. Destino / Notificación

**Opción A – Slack**  
Herramienta: `Slack Node`

**Opción B – Email**  
Herramienta: `SMTP / Gmail Node`

---

### 6. Manejo básico de errores

- Error Trigger (n8n)
- Reintentos controlados
- Notificación de error al equipo

