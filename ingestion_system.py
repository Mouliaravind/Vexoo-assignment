def load_document(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def sliding_window(text, window_size=200, overlap=50):
    chunks = []
    step = window_size - overlap

    for i in range(0, len(text), step):
        chunk = text[i:i + window_size]
        if chunk:
            chunks.append(chunk)

    return chunks

def summarize(text):
    return text[:100]   # first 100 characters

def categorize(text):
    text = text.lower()

    if "machine learning" in text or "ai" in text or "deep learning" in text:
        return "Technology"
    elif "finance" in text or "price" in text:
        return "Finance"
    elif "law" in text or "legal" in text:
        return "Legal"
    else:
        return "General"
    
def extract_keywords(text):
    words = text.split()
    return list(set(words[:10]))

from difflib import SequenceMatcher

def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def search(query, pyramid):
    best_score = 0
    best_result = None

    for item in pyramid:
        # compare with summary
        score = similarity(query, item["summary"])

        # also check keywords
        keyword_text = " ".join(item["keywords"])
        score = max(score, similarity(query, keyword_text))

        if score > best_score:
            best_score = score
            best_result = item

    return best_result


if __name__ == "__main__":
    text = load_document("sample.txt")
    chunks = sliding_window(text)

    pyramid = []

    for chunk in chunks:
        data = {
            "raw": chunk,
            "summary": summarize(chunk),
            "category": categorize(chunk),
            "keywords": extract_keywords(chunk)
        }
        pyramid.append(data)

    #  Query input
    query = input("\nEnter your query: ")

    result = search(query, pyramid)

    print("\n--- Best Match ---")
    print("Summary:", result["summary"])
    print("Category:", result["category"])
    print("Keywords:", result["keywords"])