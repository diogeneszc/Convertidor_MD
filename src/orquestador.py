from pathlib import Path
from src.estrategias.base import EstrategiaConversion
from src.servicios.gestor_archivos import GestorArchivos

class OrquestadorConversion:
    """Coordina el procesamiento de archivos delegando cada formato a su estrategia."""

    def __init__(self, gestor_archivos: GestorArchivos, estrategias: list[EstrategiaConversion]):
        self._gestor = gestor_archivos
        self._estrategias = estrategias

    def ejecutar(self) -> None:
        archivos = self._gestor.obtener_archivos_entrada()

        if not archivos:
            print("La carpeta 'entrada' está vacía.")
            return

        print(f"Se encontraron {len(archivos)} archivo(s). Iniciando conversión...\n")

        for archivo in archivos:
            print(f"Procesando: {archivo.name} ...")
            estrategia = self._seleccionar_estrategia(archivo)

            if not estrategia:
                print(f"  [AVISO] No hay una estrategia configurada para {archivo.name}")
                continue

            try:
                if estrategia.convertir(archivo, self._gestor.carpeta_salida):
                    self._gestor.mover_a_historico(archivo)
            except Exception as e:
                print(f"  [ERROR] No se pudo convertir {archivo.name}: {e}")

        print("\n¡Proceso finalizado!")

    def _seleccionar_estrategia(self, archivo: Path) -> EstrategiaConversion | None:
        for estrategia in self._estrategias:
            if estrategia.puede_procesar(archivo):
                return estrategia
        return None