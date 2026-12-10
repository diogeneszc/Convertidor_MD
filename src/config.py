import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    MODELO_GEMINI: str = "gemini-flash-lite-latest"

    RUTA_ENTRADA: Path = Path("entrada")
    RUTA_SALIDA: Path = Path("salida")
    RUTA_HISTORICO: Path = Path("historico")

    PROMPT_IMAGEN_ES: str = (
        "Analiza esta imagen y responde estrictamente en español. "
        "Transcribe todo el texto visible con exactitud. Si es un diseño UI, "
        "captura de pantalla o diagrama técnico, describe su estructura, "
        "componentes y lógica de forma clara en formato Markdown."
    )

    CARPETAS_IGNORADAS: set[str] = {
        "node_modules", ".git", ".svn", ".hg", "target", "build", "dist", "out",
        ".next", ".nuxt", "__pycache__", ".pytest_cache", "venv", "env", ".venv",
        ".idea", ".vscode", "coverage", ".gradle", ".mvn", "bin", "obj"
    }

    ARCHIVOS_IGNORADOS: set[str] = {
        "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "composer.lock",
        "Cargo.lock", ".DS_Store", "Thumbs.db", ".env", ".env.local",
        ".env.development", ".env.production"
    }

    EXTENSIONES_IGNORADAS: set[str] = {
        ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".webp", ".bmp",
        ".mp4", ".mp3", ".wav", ".avi", ".mov", ".pdf", ".zip", ".rar", ".7z",
        ".tar", ".gz", ".exe", ".dll", ".so", ".dylib", ".class", ".jar", ".war",
        ".pyc", ".pyo", ".o", ".a", ".woff", ".woff2", ".ttf", ".eot", ".db", ".sqlite"
    }

    MAPA_LENGUAJES: dict[str, str] = {
        ".js": "javascript", ".mjs": "javascript", ".cjs": "javascript",
        ".jsx": "jsx", ".ts": "typescript", ".tsx": "tsx",
        ".java": "java", ".py": "python", ".c": "c", ".h": "c",
        ".cpp": "cpp", ".hpp": "cpp", ".cc": "cpp", ".cs": "csharp",
        ".go": "go", ".rs": "rust", ".php": "php", ".rb": "ruby",
        ".html": "html", ".htm": "html", ".css": "css", ".scss": "scss",
        ".sql": "sql", ".json": "json", ".xml": "xml",
        ".yml": "yaml", ".yaml": "yaml", ".properties": "properties",
        ".sh": "bash", ".bash": "bash", ".bat": "batch", ".ps1": "powershell",
        ".md": "markdown", ".toml": "toml", ".ini": "ini", ".gradle": "groovy"
    }

    @classmethod
    def validar(cls) -> None:
        if not cls.GEMINI_API_KEY:
            raise ValueError("No se encontró GEMINI_API_KEY en el archivo .env")