import re


CLAIM_PATTERNS = [
    r"\b\d+%",
    r"\b\d{4}\b",
    r"\$\d+[\d,]*",
    r"\b\d+(?:\.\d+)?\s?(million|billion|trillion)\b",
]


IMPORTANT_KEYWORDS = [
    "increase",
    "decrease",
    "growth",
    "market",
    "revenue",
    "users",
    "according to",
    "survey",
    "report",
    "study",
]



def sentence_split(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if len(s.strip()) > 20]



def contains_claim(sentence):
    for pattern in CLAIM_PATTERNS:
        if re.search(pattern, sentence, re.IGNORECASE):
            return True

    for keyword in IMPORTANT_KEYWORDS:
        if keyword.lower() in sentence.lower():
            return True

    return False



def extract_claims(text):
    sentences = sentence_split(text)

    claims = []

    for sentence in sentences:
        if contains_claim(sentence):
            claims.append(sentence)

    unique_claims = list(dict.fromkeys(claims))

    return unique_claims[:15]