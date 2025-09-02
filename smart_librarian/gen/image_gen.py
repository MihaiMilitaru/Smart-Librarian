import base64, openai
from ..config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def generate_cover(title: str, summary: str) -> str | None:
    prompt = f"Book cover illustration for '{title}'. Themes: {summary[:200]}..."
    try:
        result = openai.images.generate(
            model="gpt-image-1", prompt=prompt, size="512x512"
        )
        image_base64 = result.data[0].b64_json
        image_bytes = base64.b64decode(image_base64)
        filename = f"cover_{title.replace(' ', '_')}.png"
        with open(filename, "wb") as f:
            f.write(image_bytes)
        return filename
    except Exception as e:
        print("⚠️ Eroare la generarea imaginii:", repr(e))
        return None
