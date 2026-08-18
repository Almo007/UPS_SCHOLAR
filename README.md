# UPScholar - Búsqueda Académica Inteligente

UPScholar es una plataforma de búsqueda diseñada para explorar una base de datos de artículos académicos. Ofrece dos modos de búsqueda potentes: una búsqueda tradicional basada en TF-IDF y una búsqueda semántica avanzada que utiliza embeddings de modelos de lenguaje grandes (LLM) a través de la API de Google Gemini.

## Características

- **Búsqueda Dual**: Elige entre la búsqueda tradicional por palabras clave (TF-IDF) o la búsqueda semántica inteligente (LLM Embeddings) para encontrar los artículos más relevantes.
- **Recomendaciones Contextuales**: Cada resultado principal viene con recomendaciones de artículos similares, permitiendo una exploración más profunda del tema.
- **Interfaz Limpia y Rápida**: Una interfaz de usuario sencilla construida con HTML, CSS y JavaScript puro, que se comunica de forma asíncrona con el backend.
- **Backend Potente**: Construido con FastAPI, ofrece un rendimiento alto y una API robusta para procesar las búsquedas.
- **Fácil Instalación**: Scripts de automatización para Windows (`.bat`) que configuran el entorno y las dependencias con un solo clic.

## Tecnologías Utilizadas

- **Backend**:
  - **Lenguaje**: Python 3.11
  - **Framework**: FastAPI
  - **Servidor**: Uvicorn
  - **Librerías Principales**:
    - `polars` y `numpy` para manipulación de datos de alto rendimiento.
    - `nltk` para procesamiento de lenguaje natural (tokenización, stopwords).
    - `google-generativeai` para la generación de embeddings semánticos.
    - `python-dotenv` para la gestión de variables de entorno.

- **Frontend**:
  - HTML5, CSS3, JavaScript (Vanilla JS)

- **Entorno y Despliegue**:
  - Entorno virtual de Python (`.venv`).
  - Scripts de Windows (`.bat`) para instalación y ejecución.

## Estructura del Proyecto

```
UPS_SCHOLAR/
├── backend/
│   ├── app/            # Lógica principal de la aplicación FastAPI
│   ├── data/           # Datos estáticos (documentos.csv)
│   └── .venv/          # Entorno virtual de Python (ignorado por Git)
├── frontend/
│   └── app/            # Archivos HTML, CSS y JS de la interfaz
├── .env                # Archivo para variables de entorno (API Key)
├── install.bat         # Script para instalar dependencias
├── start.bat           # Script para iniciar la aplicación
└── stop.bat            # Script para detener la aplicación
```

## Instalación y Configuración

Sigue estos pasos para poner en marcha el proyecto en una máquina con Windows.

### Prerrequisitos

- **Python 3.11**: Asegúrate de tener Python 3.11 instalado y de que el lanzador `py.exe` esté disponible en el PATH del sistema. Puedes descargarlo desde el sitio oficial de Python.

### Pasos

1.  **Clonar el Repositorio**:
    ```bash
    git clone <URL_DEL_REPOSITORIO>
    cd UPS_SCHOLAR
    ```

2.  **Configurar la Clave de API**:
    - Crea un archivo llamado `.env` en la raíz del proyecto.
    - Añade tu clave de API de Google Gemini al archivo de la siguiente manera:
      ```
      GOOGLE_API_KEY=TU_CLAVE_DE_API_AQUI
      ```
    - Puedes obtener una clave desde Google AI Studio.

3.  **Instalar Dependencias**:
    - Haz doble clic en el archivo `install.bat`.
    - Este script creará un entorno virtual para el backend, instalará todas las dependencias de Python necesarias y descargará los recursos de NLTK. Espera a que el proceso finalice.

## ¿Cómo Usar la Aplicación?

1.  **Iniciar la Aplicación**:
    - Ejecuta el archivo `start.bat` haciendo doble clic sobre él.
    - Se abrirán dos ventanas de terminal: una para el backend (que se ejecuta en `http://localhost:8000`) y otra para el frontend (que se ejecuta en `http://localhost:8080`).

2.  **Acceder a la Interfaz**:
    - Abre tu navegador web y navega a `http://localhost:8080`.

3.  **Realizar Búsquedas**:
    - **Búsqueda Tradicional**: Escribe tu consulta y haz clic en el botón "Buscar". Los resultados se basarán en la relevancia calculada con TF-IDF.
    - **Búsqueda con LLM**: Escribe tu consulta y haz clic en "LLM Embeddings". Los resultados se basarán en la similitud semántica calculada con los embeddings de Gemini.

4.  **Detener la Aplicación**:
    - Para detener los servidores, ejecuta el archivo `stop.bat`. Esto cerrará la ventana del backend. La ventana del frontend se puede cerrar manualmente.