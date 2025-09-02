import speech_recognition as sr

_recognizer = sr.Recognizer()

def listen(lang: str = "ro-RO") -> str:
    with sr.Microphone() as source:
        print("🎤 Spune ceva...")
        audio = _recognizer.listen(source)
        try:
            text = _recognizer.recognize_google(audio, language=lang)
            print("Tu (voce):", text)
            return text
        except sr.UnknownValueError:
            print("❌ Nu am înțeles.")
        except sr.RequestError:
            print("⚠️ Serviciul nu funcționează.")
        return ""
