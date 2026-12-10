from pathlib import Path

class GestorArchivos:
    """Administra la lectura de archivos de entrada y su limpieza tras la conversión."""

    def __init__(self, carpeta_entrada: Path, carpeta_salida: Path):
        self.carpeta_entrada = carpeta_entrada
        self.carpeta_salida = carpeta_salida
        self.carpeta_entrada.mkdir(exist_ok=True)
        self.carpeta_salida.mkdir(exist_ok=True)

    def obtener_archivos_entrada(self) -> list[Path]:
        return [
            f for f in self.carpeta_entrada.iterdir()
            if f.is_file() and not f.name.startswith(".")
        ]

    def gestionar_limpieza(self, archivos_convertidos: list[Path]) -> None:
        if not archivos_convertidos:
            return

        print("\n--- Limpieza de la carpeta 'entrada' ---")
        if len(archivos_convertidos) == 1:
            archivo = archivos_convertidos[0]
            respuesta = input(f"¿Deseas eliminar '{archivo.name}' de 'entrada'? (s/n): ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                self._eliminar_seguro(archivo)
            else:
                print(f"  [CONSERVADO] {archivo.name}")
        else:
            opcion = input(
                f"Se convirtieron {len(archivos_convertidos)} archivos. "
                "¿Deseas eliminarlos de 'entrada'? (s = todos / n = ninguno / u = uno por uno): "
            ).strip().lower()

            if opcion in ("s", "si", "sí"):
                for archivo in archivos_convertidos:
                    self._eliminar_seguro(archivo)
            elif opcion == "u":
                for archivo in archivos_convertidos:
                    resp = input(f"  ¿Eliminar '{archivo.name}'? (s/n): ").strip().lower()
                    if resp in ("s", "si", "sí"):
                        self._eliminar_seguro(archivo)
                    else:
                        print(f"    [CONSERVADO] {archivo.name}")
            else:
                print("  Se conservaron todos los archivos en 'entrada'.")

    def _eliminar_seguro(self, archivo: Path) -> None:
        try:
            archivo.unlink()
            print(f"  [ELIMINADO] {archivo.name}")
        except Exception as e:
            print(f"  [AVISO] No se pudo eliminar {archivo.name} (puede estar abierto en otro programa): {e}")