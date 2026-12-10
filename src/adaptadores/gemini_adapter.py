import base64
from google import genai
from google.genai import types

class AdaptadorGemini:
    """Adapta el SDK oficial de Google Gemini a la interfaz esperada por MarkItDown."""

    def __init__(self, api_key: str):
        self.client = genai.Client(
            api_key=api_key,
            http_options={"api_version": "v1beta"}
        )
        self.chat = self
        self.completions = self

    def create(self, model: str, messages: list[dict], **kwargs):
        contenidos = []
        for msg in messages:
            content = msg.get("content", "")
            if isinstance(content, str):
                contenidos.append(content)
            elif isinstance(content, list):
                for item in content:
                    if item.get("type") == "text":
                        contenidos.append(item["text"])
                    elif item.get("type") == "image_url":
                        url = item["image_url"]["url"]
                        header, b64_data = url.split(",", 1)
                        mime_type = header.split(";")[0].replace("data:", "")
                        contenidos.append(
                            types.Part.from_bytes(
                                data=base64.b64decode(b64_data),
                                mime_type=mime_type
                            )
                        )

        respuesta = self.client.models.generate_content(
            model=model,
            contents=contenidos
        )

        class Mensaje:
            content = respuesta.text

        class Opcion:
            message = Mensaje()

        class Respuesta:
            choices = [Opcion()]

        return Respuesta()