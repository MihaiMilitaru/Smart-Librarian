from ..data.books import book_summaries, get_summary_by_title
from ..moderation.filters import is_offensive
from ..speech.tts import speak
from ..speech.stt import listen
from ..gen.image_gen import generate_cover
from ..vectorstore.chroma_store import BookVectorStore

class SmartLibrarian:
    def __init__(self):
        self.store = BookVectorStore()
        for i, (title, summary) in enumerate(book_summaries.items()):
            self.store.add_book(i, title, summary)

    def handle_query(self, query: str):
        if is_offensive(query):
            msg = "⚠️ Te rog să folosești un limbaj politicos."
            print(msg); speak(msg); return
        results = self.store.query(query, n_results=2)
        if results.get("metadatas"):
            best_match = results["metadatas"][0][0]["title"]
            recommendation = f"Îți recomand: {best_match}"
            summary = get_summary_by_title(best_match)
            print(f"\n📚 {recommendation}\n🔎 Rezumat: {summary}\n")
            speak(recommendation)
            generate_cover(best_match, summary)
        else:
            msg = "❌ Nu am găsit nicio recomandare potrivită."
            print(msg); speak(msg)

    def run_cli(self):
        print("🤖 Bun venit la Smart Librarian!")
        print("Scrie 'voice' pentru a vorbi, 'exit' pentru a ieși.\n")
        while True:
            query = input("Tu: ")
            if query.lower() == "voice":
                query = listen(); 
                if not query: continue
            if query.lower() in {"exit","quit","stop"}:
                msg = "👋 La revedere!"; print(msg); speak(msg); break
            self.handle_query(query)
