import re


def search_chunks(items: list[dict], query: str) -> list[dict]:
    query_words = query.lower().split()
    matches = []

    for item in items:
        chunk = item["text"]
        chunk_lower = chunk.lower()

        score = 0
        for word in query_words:
            if word in chunk_lower:
                score += 1

        if score > 0:
            matches.append({
                "file_name": item["file_name"],
                "text": chunk,
                "score": score
            })

    matches.sort(key=lambda item: item["score"], reverse=True)
    return matches


def extract_relevant_sentences(text: str, query: str):
    sentences = re.split(r'[.!?]', text)
    query_words = query.lower().split()

    scored_matches = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        sentence_lower = sentence.lower()
        score = 0

        for word in query_words:
            if word in sentence_lower:
                score += 1

        if score > 0:
            scored_matches.append((score, sentence))

    scored_matches.sort(key=lambda item: item[0], reverse=True)

    return [sentence for _, sentence in scored_matches]