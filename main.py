from src.config import Config
from src.adaptadores.gemini_adapter import AdaptadorGemini
from src.estrategias.zip_strategy import EstrategiaZip
from src.estrategias.markitdown_strategy import EstrategiaMarkItDown
from src.service.gestor_archivos import GestorArchivos
from src.orquestador import OrquestadorConversion

def main():
    Config.validar()

    # 1. Instanciar dependencias
    adaptador_gemini = AdaptadorGemini(api_key=Config.GEMINI_API_KEY)
    gestor_archivos = GestorArchivos(
        carpeta_entrada=Config.RUTA_ENTRADA,
        carpeta_salida=Config.RUTA_SALIDA,
        carpeta_historico=Config.RUTA_HISTORICO
    )

    # 2. Registrar estrategias disponibles (en orden de prioridad)
    estrategias = [
        EstrategiaZip(),
        EstrategiaMarkItDown(llm_client=adaptador_gemini, modelo=Config.MODELO_GEMINI),
    ]

    # 3. Inyectar dependencias y ejecutar
    app = OrquestadorConversion(gestor_archivos=gestor_archivos, estrategias=estrategias)
    app.ejecutar()

if __name__ == "__main__":
    main()