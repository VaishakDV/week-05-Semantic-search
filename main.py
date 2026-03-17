from searcher import Searcher


def chunk_text(text, chunk_size=40, overlap=10):
    words = text.split()
    chunks = []
    i = 0

    while i < len(words):
        chunk = words[i:i + chunk_size]
        chunks.append(" ".join(chunk))
        i += chunk_size - overlap

    return chunks


def main():
    print("\n" + "="*50)
    print("     SEMANTIC SEARCH ENGINE")
    print("="*50 + "\n")

    searcher = Searcher()

    sample_text = """
    Sherlock Holmes was a brilliant detective who lived 
    at 221B Baker Street in London. He was known for his 
    extraordinary powers of observation and deduction.
    His closest friend was Dr. John Watson, a former 
    army doctor who documented many of Holmes's cases.
    Holmes had a deep passion for science and often 
    conducted chemical experiments in his flat.
    He played the violin beautifully, especially late 
    at night when he was deep in thought.
    Professor Moriarty was Holmes's greatest enemy,
    a criminal mastermind Holmes described as the 
    Napoleon of crime. Their final confrontation took 
    place at the Reichenbach Falls in Switzerland.
    Holmes had a complicated relationship with his 
    brother Mycroft, who worked for the British government
    and was even more brilliant than Sherlock himself.
    Watson admired Holmes deeply but was often frustrated
    by his cold and calculating nature.
    Holmes occasionally used cocaine when he had no 
    interesting cases to occupy his brilliant mind.
    """

    chunks = chunk_text(sample_text)
    searcher.add_chunks(chunks, source="sherlock")

    print("\nSemantic Search Ready!")
    print("Type your question or 'quit' to exit\n")

    while True:
        query = input("Search: ").strip()

        if not query:
            continue

        if query.lower() == "quit":
            print("\nGoodbye!")
            break

        results = searcher.search(query, n_results=3)

        print(f"\nTop {len(results)} results:\n")
        for i, match in enumerate(results, start=1):
            print(f"{i}. Distance: {match['distance']:.4f}")
            print(f"   {match['text']}")
            print()


if __name__ == "__main__":
    main()