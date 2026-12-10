from abc import ABC, abstractmethod
from pathlib import Path

class EstrategiaConversion(ABC):
    """Contrato base para cualquier estrategia de conversión de archivos a Markdown."""

    @abstractmethod
    def puede_procesar(self, archivo: Path) -> bool:
        """Indica si esta estrategia soporta el tipo de archivo recibido."""
        pass

    @abstractmethod
    def convertir(self, archivo: Path, carpeta_salida: Path) -> bool:
        """Ejecuta la conversión y devuelve True si se completó con éxito."""
        pass