from scanner import scan_documents
from parser import read_document
from chunker import chunk_text
from search import search_chunks
from search import extract_relevant_sentences

DOCS_PATH = "../data/docs"


def main():
    files = scan_documents(DOCS_PATH)

    if not files:
        print("No documents found.")
        return

    all_chunks = []

    for file in files:
        text = read_document(file)
        chunks = chunk_text(text)

        for chunk in chunks:
            all_chunks.append({
                "file_name": file.name,
                "text": chunk
            })

    print(f"Loaded {len(all_chunks)} chunks from {len(files)} document(s).")

    while True:
        query = input("\nAsk something (or type 'exit'): ").strip()

        if query.lower() == "exit":
            print("Goodbye.")
            break

        matches = search_chunks(all_chunks, query)

        if not matches:
            print("\nNo matches found.")
            continue

        print("\nBest match:\n")

        best_match = matches[0]

        print(f"File: {best_match['file_name']}")
        print(f"Score: {best_match['score']}")

        sentences = extract_relevant_sentences(best_match["text"], query)

        if sentences:
            print(f"Answer: {sentences[0]}")
        else:
            print("Answer: No relevant sentence found.")

        print("-" * 40)


if __name__ == "__main__":
    main()