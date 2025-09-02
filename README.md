# Smart Librarian
# 📚 Smart Librarian  

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)  
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)  
[![Build](https://img.shields.io/badge/Build-Passing-brightgreen)]()  
[![Tests](https://img.shields.io/badge/Tests-Pytest-orange)](https://docs.pytest.org/)  

**Smart Librarian** is a modular Python CLI project that recommends books from a small in-memory database, can **listen to your voice** (speech recognition), **speak back** (text-to-speech), and even **generate book cover images** using the OpenAI Images API.  

It combines:  
- **ChromaDB** for semantic search  
- **SpeechRecognition** for microphone input  
- **pyttsx3** for voice output  
- **OpenAI API** for embeddings and image generation  
- A simple **offensive language filter**  

---

## 🚀 Features
- Query a small database of classic books in natural language  
- Get recommendations with summaries  
- Speak your query (voice mode) and hear the recommendation  
- Generate a cover image for the recommended book  
- Prevents offensive language usage  

---

## 🛠️ Setup  

### 1. Clone or unzip  
```bash
unzip smart_librarian_full.zip -d smart_librarian_project
cd smart_librarian_project
```

### 2. Create a virtual environment  
```bash
python -m venv .venv
```

### 3. Install dependencies  
```bash
pip install -r requirements.txt
source .venv/bin/activate     # Windows: .venv\Scripts\activate
```

### 4. OS-specific notes  

**Linux**:  
```bash
sudo apt-get install portaudio19-dev
```  

**macOS**:  
```bash
brew install portaudio
```  

**Windows**:  
```bash
pip install pipwin
pipwin install pyaudio
```  

### 5. Configure environment  

Copy the example env file:  
```bash
cp .env.example .env
```

Edit `.env` and set your OpenAI API key:  
```
OPENAI_API_KEY=sk-...
```

---

## ▶️ Run the program  
```bash
python main.py
```

---

## 💡 Usage  

Once running, you can:  

**Type queries:**  
```
Tu: recomandă-mi o carte despre supraveghere
```

**Enable voice mode:**  
```
Tu: voice
🎤 Spune ceva...
```

**Quit:**  
```
Tu: exit
```

---

### Example Output  

```
🤖 Bun venit la Smart Librarian!
Poți scrie întrebări sau spune 'voice' pentru a activa modul vocal.
Scrie 'exit' pentru a ieși.

Tu: distopie despre cenzură
📚 Îți recomand: Fahrenheit 451
🔎 Rezumat: Romanul lui Ray Bradbury prezintă o lume unde cărțile sunt interzise...
🖼️ Coperta salvată ca: cover_Fahrenheit_451.png
```

---

## 🧪 Testing  

### Manual Testing  
- Run `python main.py`  
- Ask for books with different themes (`dragoni`, `rasism`, `aventură`)  
- Try voice if you have a microphone  
- Check that a cover image (`cover_<title>.png`) is created  

### Automated Testing (basic)  
You can run `pytest` (if installed) with a minimal test file like `tests/test_core.py`:  

```python
from smart_librarian.data.books import get_summary_by_title
from smart_librarian.moderation.filters import is_offensive

def test_book_lookup():
    assert "1984" in get_summary_by_title("1984")

def test_offensive_filter():
    assert is_offensive("idiot")
    assert not is_offensive("carte frumoasă")
```

Run tests:  
```bash
pytest
```

---

## 📂 Project Structure  

```
smart_librarian/
├─ smart_librarian/
│  ├─ data/          # Book database
│  ├─ moderation/    # Offensive language filters
│  ├─ speech/        # TTS + STT
│  ├─ gen/           # Image generation
│  ├─ vectorstore/   # ChromaDB wrapper
│  ├─ bot/           # Assistant logic
│  └─ config.py      # Settings
├─ main.py           # Entry point
├─ requirements.txt
├─ .env.example
└─ README.md
```

---

## 🔒 Security Notes  

- Never commit `.env` with your real API key  
- Use a proper secret manager in production (Vault, AWS Secrets Manager, etc.)  

