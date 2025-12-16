## Autor
Fernando Vela

# EJERCICIO 3 – IA Aplicada  
## Diseño de Asistente Interno basado en RAG (Retrieval-Augmented Generation)

**Objetivo del sistema:** Diseñar un asistente interno en **español** capaz de responder preguntas sobre
documentos corporativos (procedimientos, proyectos, políticas), utilizando **únicamente información interna validada**,
con alta trazabilidad, bajo riesgo de alucinaciones y arquitectura escalable.

> **Nota:** Este documento describe **diseño y responsabilidades técnicas**
---

## 1️ Patrón Arquitectónico

### Retrieval-Augmented Generation (RAG)

El sistema utiliza el patrón **RAG**, que combina:

- Búsqueda semántica en documentos internos mediante embeddings
- Generación controlada de respuestas usando un LLM
- Reducción de alucinaciones al restringir el conocimiento al contexto recuperado

Este patrón es el estándar actual para asistentes empresariales por su **seguridad, control y explicabilidad**.

---

## 2️ Arquitectura General

| Capa | Herramientas / Servicios |
| --- | --- |
| Lenguaje principal | Python |
| Framework IA | LangChain |
| Backend API | FastAPI |
| Modelo de Embeddings | OpenAI Embeddings (`text-embedding-3-large`) |
| Base de Datos Vectorial | Pinecone (alternativas: Weaviate, FAISS on-premise) |
| LLM | OpenAI GPT-4 / GPT-4o / GPT-4o mini |
| Almacenamiento de Documentos | Amazon S3 (alternativas: SharePoint, Google Drive) |

---

## 3️ Almacenamiento de Documentos

### Tipos de documentos soportados
- PDF
- DOCX
- Markdown
- TXT

### Ubicación
- Amazon S3 (para escalabilidad y control de acceso)
- Alternativas: SharePoint, Google Drive

### Justificación
- Se reutilizan repositorios documentales existentes
- Se evita duplicar infraestructura
- Facilita versionado y control de accesos

---

## 4️ Pipeline de Ingesta e Indexación (Offline)

Este pipeline se ejecuta de forma **batch** o bajo demanda.

### Herramientas
- Python
- LangChain (`Document Loaders`, `RecursiveTextSplitter`)
- OpenAI Embeddings API
- Pinecone SDK

### Responsabilidades en Python
1. Leer documentos desde S3
2. Extraer texto según el tipo de archivo
3. Dividir el contenido en **chunks de 500–1000 tokens**
4. Asociar metadatos a cada chunk:
   - tipo de documento
   - área (RRHH, Legal, Tecnología, etc.)
   - fecha
   - versión
   - origen (archivo fuente)
5. Convertir cada chunk en un embedding vectorial
6. Insertar embeddings y metadatos en la base vectorial

### Justificación técnica
- El chunking mejora la precisión de recuperación
- Los metadatos permiten filtros por contexto empresarial
- Separar indexación (offline) de consultas (online) reduce costos

---

## 5️ Base de Datos Vectorial

### Opciones evaluadas
- Pinecone (Para SaaS, alta disponibilidad)
- Weaviate
- FAISS (escenarios on-premise)

### Responsabilidades
- Almacenar embeddings
- Ejecutar búsquedas por similitud semántica (KNN / cosine similarity)
- Retornar el **Top-K** de chunks relevantes

### Justificación
- Optimizadas para espacios vectoriales de alta dimensión
- Escalan mejor que bases relacionales tradicionales

---

## 6️ Modelo de Lenguaje (LLM)

### Servicio
- OpenAI GPT-4 / GPT-4o / GPT-4o mini
  (alternativa enterprise: Claude 3)

### Rol del LLM
- Redactar respuestas claras en español
- Utilizar exclusivamente el contexto recuperado
- Rechazar responder si el contexto es insuficiente

### Justificación
- Minimiza alucinaciones
- Permite auditoría de respuestas
- Separa conocimiento (documentos) de razonamiento (LLM)

---

## 7️ Flujo de Consulta del Usuario (Online)

1. El usuario realiza una pregunta en español
2. FastAPI recibe la solicitud
3. Python genera el embedding de la pregunta
4. La base vectorial ejecuta búsqueda por similitud
5. Se recuperan los **Top-K chunks relevantes**
6. Se construye el prompt con:
   - Instrucciones del sistema
   - Contexto recuperado
   - Pregunta del usuario
7. El LLM genera la respuesta final
8. Se retorna la respuesta al usuario
9. (Opcional) Se muestran las fuentes utilizadas

---

## 8️ Manejo Básico de Errores y Control

### Casos contemplados
- **Sin contexto relevante**:
  - Respuesta controlada:
    > “No se encontró información interna suficiente para responder esta consulta.”

### Observabilidad y control
- Logging de:
  - preguntas realizadas
  - documentos consultados
  - latencia y uso de tokens
- Control de acceso por roles (fase futura)

### Justificación
- Transparencia prioritaria en entornos corporativos
- Se evitan respuestas incorrectas o especulativas

---

## 9️ Escalabilidad y Reutilización del Sistema

El diseño del asistente está pensado para **escalar progresivamente** y **reutilizar componentes**, sin necesidad de reescrituras complejas:

- **Separación clara de responsabilidades**
  - Pipeline de ingesta e indexación (offline)
  - Servicio de consulta y generación (online)
  Esto permite escalar cada componente de forma independiente.

- **Reutilización de código**
  - El pipeline de embeddings puede reutilizarse para:
    - Nuevos tipos de documentos
    - Otras áreas de la empresa
    - Asistentes especializados (RRHH, Legal, Operaciones)
  - El backend FastAPI puede servir múltiples asistentes usando distintos índices vectoriales.

- **Escalabilidad horizontal**
  - El backend puede escalar añadiendo instancias según demanda
  - La base vectorial escala de forma gestionada (Pinecone / Weaviate)

- **Evolución futura**
  - Control de acceso por rol
  - Feedback humano (Human-in-the-loop)
  - Versionado de documentos y embeddings
  - Métricas de calidad de respuesta

Este enfoque permite **reciclar código, controlar costos y escalar por etapas**.


