import zipfile
from pathlib import Path
from src.config import Config
from src.estrategias.base import EstrategiaConversion

class EstrategiaZip(EstrategiaConversion):
    """Empaqueta proyectos comprimidos en .zip filtrando dependencias y binarios."""

    def puede_procesar(self, archivo: Path) -> bool:
        return archivo.suffix.lower() == ".zip"

    def convertir(self, archivo: Path, carpeta_salida: Path) -> bool:
        archivos_validos = []
        omitidos = 0

        with zipfile.ZipFile(archivo, "r") as zf:
            for info in sorted(zf.infolist(), key=lambda x: x.filename):
                if info.is_dir():
                    continue

                ruta_relativa = info.filename.replace("\\", "/")
                partes = ruta_relativa.split("/")
                nombre_archivo = partes[-1]
                extension = Path(nombre_archivo).suffix.lower()

                if any(p in Config.CARPETAS_IGNORADAS for p in partes[:-1]):
                    omitidos += 1
                    continue
                if nombre_archivo in Config.ARCHIVOS_IGNORADOS or extension in Config.EXTENSIONES_IGNORADAS:
                    omitidos += 1
                    continue

                raw_bytes = zf.read(info.filename)
                if b"\x00" in raw_bytes[:1024]:
                    omitidos += 1
                    continue

                try:
                    contenido = raw_bytes.decode("utf-8")
                except UnicodeDecodeError:
                    contenido = raw_bytes.decode("latin-1", errors="replace")

                archivos_validos.append((ruta_relativa, extension, nombre_archivo, contenido.rstrip()))

        if not archivos_validos:
            print(f"  [AVISO] No se encontraron archivos de código válidos dentro de {archivo.name}")
            return False

        secciones = [
            f"# Contexto del Proyecto: {archivo.stem}\n",
            "## Estructura de Archivos\n",
            "```text",
            self._generar_arbol_directorio([r[0] for r in archivos_validos]),
            "```\n",
            "## Archivos del Proyecto\n"
        ]

        for ruta_relativa, extension, nombre_archivo, contenido in archivos_validos:
            lenguaje = "dockerfile" if nombre_archivo == "Dockerfile" else Config.MAPA_LENGUAJES.get(extension, "")
            secciones.append(f"### `{ruta_relativa}`")
            secciones.append(f"````{lenguaje}")
            secciones.append(contenido)
            secciones.append("````\n")

        resultado_final = "\n".join(secciones)
        ruta_destino = carpeta_salida / f"{archivo.stem}_proyecto.md"

        with open(ruta_destino, "w", encoding="utf-8") as f:
            f.write(resultado_final)

        tokens_estimados = len(resultado_final) // 4
        print(f"  [OK] Proyecto empaquetado en: {ruta_destino}")
        print(f"       -> Archivos incluidos: {len(archivos_validos)} | Omitidos: {omitidos} | Tokens aprox.: ~{tokens_estimados:,}")
        return True

    def _generar_arbol_directorio(self, rutas: list[str]) -> str:
        arbol = {}
        for ruta in rutas:
            partes = ruta.split("/")
            actual = arbol
            for parte in partes:
                actual = actual.setdefault(parte, {})

        lineas = []

        def recorrer(nodo: dict, prefijo: str = ""):
            items = list(nodo.items())
            for i, (nombre, hijos) in enumerate(items):
                es_ultimo = (i == len(items) - 1)
                conector = "└── " if es_ultimo else "├── "
                lineas.append(f"{prefijo}{conector}{nombre}")
                if hijos:
                    extension = "    " if es_ultimo else "│   "
                    recorrer(hijos, prefijo + extension)

        recorrer(arbol)
        return "\n".join(lineas)