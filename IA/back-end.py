import os
import base64
from groq import Groq
from dotenv import load_dotenv

load_dotenv('IA/.env')
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def identificar_residuo(ruta_imagen):
    # Groq necesita la imagen codificada en base64
    with open(ruta_imagen, "rb") as image_file:
        image_base64 = base64.b64encode(image_file.read()).decode('utf-8')

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text", 
                            "text": "Actúa como experto en residuos en Colombia. Analiza esta imagen y devuelve ÚNICAMENTE un JSON con los siguientes campos: objeto_identificado, material, clasificacion_residuo y caneca_destino (Blanco para aprovechables, Negro para no aprovechables, Verde para orgánicos). Responde solo con el JSON, sin texto adicional."
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"},
                        },
                    ],
                }
            ],
            model="meta-llama/llama-4-scout-17b-16e-instruct",  # ✅ Modelo correcto actualizado 2026
            response_format={"type": "json_object"}
        )
        
        print(chat_completion.choices[0].message.content)
        return chat_completion.choices[0].message.content

    except Exception as e:
        print(f"Error con Groq: {e}")
        return None

# Ejecutar la función
resultado = identificar_residuo('IA/botella.jpg')
if resultado:
    print("\n✅ Análisis exitoso!")