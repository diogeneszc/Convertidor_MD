import shutil
from datetime import datetime
from pathlib import Path

class GestorArchivos:
    """Administra las carpetas de entrada, salida e histórico de archivos procesados."""

    def __init__(self, carpeta_entrada: Path, carpeta_salida: Path, carpeta_historico: Path):
        self.carpeta_entrada = carpeta_entrada
        self.carpeta_salida = carpeta_salida
        self.carpeta_historico = carpeta_historico

        self.carpeta_entrada.mkdir(exist_ok=True)
        self.carpeta_salida.mkdir(exist_ok=True)
        self.carpeta_historico.mkdir(exist_ok=True)

    def obtener_archivos_entrada(self) -> list[Path]:
        return [
            f for f in self.carpeta_entrada.iterdir()
            if f.is_file() and not f.name.startswith(".")
        ]

    def mover_a_historico(self, archivo: Path) -> None:
        destino = self._resolver_ruta_destino(archivo)
        try:
            shutil.move(str(archivo), str(destino))
            print(f"  [HISTORICO] Movido a: {destino}")
        except Exception as e:
            print(f"  [AVISO] No se pudo mover {archivo.name} a histórico (puede estar abierto en otro programa): {e}")

    def _resolver_ruta_destino(self, archivo: Path) -> Path:
        destino = self.carpeta_historico / archivo.name
        if not destino.exists():
            return destino

        marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
        return self.carpeta_historico / f"{archivo.stem}_{marca_tiempo}{archivo.suffix}"