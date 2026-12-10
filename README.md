# Conversor Híbrido a Markdown (MarkItDown + Gemini)

Herramienta en Python construida bajo **principios SOLID** y el patrón **Strategy**, diseñada para transformar documentos, imágenes y proyectos completos comprimidos en `.zip` a archivos **Markdown (`.md`)** limpios y estructurados, listos para usarse como contexto en asistentes de programación como **Claude Code** reduciendo al máximo el consumo de tokens.

## Características principales

* **Empaquetado inteligente de proyectos (`.zip`):**
  * Procesa el archivo comprimido directamente en memoria sin extraer carpetas temporales.
  * Filtra automáticamente directorios pesados y archivos innecesarios (`node_modules`, `.git`, `target`, `dist`, `build`, `__pycache__`, `venv`, `package-lock.json`, `.env` y archivos binarios/multimedia).
  * Genera un **árbol de directorios** al inicio del documento, incluye cada archivo con su ruta relativa y su bloque de código correspondiente, y calcula un aproximado de tokens generados.
  * No consume cuota de la API de Gemini al procesar archivos `.zip`.
* **Conversión de documentos e imágenes:**
  * Utiliza **Microsoft MarkItDown** conectado al SDK oficial de **Google Gemini (`google-genai`)** para convertir `.pdf`, `.docx`, `.xlsx`, `.pptx`, `.html`, `.jpeg` y `.png`.
  * Extrae texto mediante OCR y describe interfaces, diagramas técnicos o capturas de pantalla directamente en **español**.
* **Gestión automática de histórico:**
  * Tras cada conversión exitosa, el archivo original se mueve automáticamente desde `entrada/` hacia `historico/` para mantener limpia la bandeja de entrada sin perder respaldos (añadiendo marca de tiempo si ya existe un archivo con el mismo nombre).
* **Arquitectura modular (SOLID):**
  * Separación clara de responsabilidades entre configuración, adaptadores de IA, estrategias de conversión, gestión de archivos y orquestación.

## Requisitos previos

* **Python 3.10** o superior.
* **Git** instalado.
* Una **API Key de Google AI Studio** (gratuita en [aistudio.google.com](https://aistudio.google.com/)).

## Instalación y configuración

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone https://github.com/tu-usuario/conversor-md.git
   cd conversor-md
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv env
   ```
   * **Windows (Git Bash):**
     ```bash
     source env/Scripts/activate
     ```
   * **Windows (CMD):**
     ```cmd
     env\Scripts\activate.bat
     ```
   * **Linux / macOS:**
     ```bash
     source env/bin/activate
     ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar la API Key de Gemini:**
   Crea un archivo `.env` a partir de la plantilla incluida:
   ```bash
   cp .env.example .env
   ```
   Abre el archivo `.env` y reemplaza el valor con tu clave real:
   ```env
   GEMINI_API_KEY="AQ.TuClaveDeGoogleAIStudioAqui"
   ```

## Modo de uso

1. Ejecuta el programa una primera vez (o crea manualmente las carpetas) para generar los directorios de trabajo, y coloca tus archivos dentro de la carpeta **`entrada/`**:
   * **Proyectos completos:** súbelos comprimidos en formato `.zip`.
   * **Documentos o capturas:** súbelos en `.pdf`, `.docx`, `.xlsx`, `.pptx`, `.png` o `.jpeg`.
2. Con el entorno virtual `(env)` activo en la terminal, ejecuta:
   ```bash
   python main.py
   ```
3. Revisa los resultados:
   * En **`salida/`** encontrarás tus archivos convertidos (`nombre_proyecto.md` para archivos `.zip` y `nombre_archivo.md` para documentos e imágenes).
   * En **`historico/`** quedarán respaldados los archivos originales que ya fueron procesados.

## Estructura del proyecto

```text
conversor_MD/
├── src/
│   ├── adaptadores/
│   │   ├── __init__.py
│   │   └── gemini_adapter.py      # Adaptador del SDK oficial de Google Gemini
│   ├── estrategias/
│   │   ├── __init__.py
│   │   ├── base.py                # Contrato abstracto para estrategias de conversión
│   │   ├── zip_strategy.py        # Estrategia de filtrado y empaquetado de proyectos .zip
│   │   └── markitdown_strategy.py # Estrategia de conversión de documentos e imágenes
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── gestor_archivos.py     # Gestión de entrada, salida y traslado a histórico
│   ├── __init__.py
│   ├── config.py                  # Configuración centralizada, filtros y variables de entorno
│   └── orquestador.py             # Coordinador principal del flujo de conversión
├── entrada/                       # Carpeta local para archivos a convertir (ignorada por Git)
├── salida/                        # Carpeta local con los .md generados (ignorada por Git)
├── historico/                     # Carpeta local con respaldos de archivos procesados (ignorada por Git)
├── .env                           # Variables de entorno con tu API Key local (ignorada por Git)
├── .env.example                   # Plantilla de configuración de variables de entorno
├── .gitignore                     # Reglas de exclusión para Git
├── main.py                        # Punto de entrada e inyección de dependencias
├── README.md                      # Documentación e instructivo de uso
└── requirements.txt               # Lista de dependencias de Python
```