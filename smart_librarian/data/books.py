book_summaries = {
    "1984": "Distopie clasică despre supraveghere și libertate.",
    "The Hobbit": "Aventura hobbitului Bilbo pentru comoara piticilor.",
    "Fahrenheit 451": "Lume unde cărțile sunt interzise și arse.",
    "Brave New World": "Societate controlată prin tehnologie și droguri.",
    "Dune": "Povestea lui Paul Atreides pe planeta Arrakis.",
    "To Kill a Mockingbird": "Despre rasism și justiție în Sudul Americii.",
    "The Catcher in the Rye": "Adolescența lui Holden Caulfield.",
    "The Lord of the Rings": "Lupta dintre bine și rău pentru Inelul Suprem.",
    "Harry Potter and the Philosopher's Stone": "Începutul seriei magice la Hogwarts.",
    "Animal Farm": "Fabulă politică despre corupție și putere."
}

def get_summary_by_title(title: str) -> str:
    return book_summaries.get(title, "Cartea nu a fost găsită în baza de date.")
