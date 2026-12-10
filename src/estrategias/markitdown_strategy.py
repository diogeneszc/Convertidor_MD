from pathlib import Path
from markitdown import MarkItDown
from src.config import Config
from src.estrategias.base import EstrategiaConversion

class EstrategiaMarkItDown(EstrategiaConversion):
    """Convierte documentos (PDF, Office, HTML) e imágenes usando MarkItDown + IA."""

    def __init__(self, llm_client, modelo: str):
        self._md = MarkItDown(llm_client=llm_client, llm_model=modelo)

    def puede_procesar(self, archivo: Path) -> bool:
        return archivo.suffix.lower() != ".zip"

    def convertir(self, archivo: Path, carpeta_salida: Path) -> bool:
        resultado = self._md.convert(
            str(archivo),
            llm_prompt=Config.PROMPT_IMAGEN_ES
        )
        ruta_destino = carpeta_salida / f"{archivo.stem}.md"

        with open(ruta_destino, "w", encoding="utf-8") as f:
            f.write(resultado.text_content)

        print(f"  [OK] Guardado en: {ruta_destino}")
        return True