import pyttsx3
from ..config import TTS_RATE, TTS_VOICE

_engine = pyttsx3.init()
_engine.setProperty("rate", TTS_RATE)
if TTS_VOICE:
    try:
        _engine.setProperty("voice", TTS_VOICE)
    except Exception:
        pass

def speak(text: str):
    _engine.say(text)
    _engine.runAndWait()
