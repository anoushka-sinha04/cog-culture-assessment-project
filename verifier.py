from tavily import TavilyClient
import streamlit as st

client = TavilyClient(api_key=st.secrets["TAVILY_API_KEY"])

POSITIVE_WORDS = [
    "confirmed",
    "reported",
    "according",
    "official",
    "research",
    "study",
]


NEGATIVE_WORDS = [
    "false",
    "incorrect",
    "outdated",
    "misleading",
]

def classify_claim(claim, web_text):
    claim_lower = claim.lower()
    web_lower = web_text.lower()

    matches = 0

    important_terms = claim_lower.split()

    for term in important_terms:
        if len(term) > 4 and term in web_lower:
            matches += 1

    if matches >= 5:
        return "Verified"

    elif matches >= 2:
        return "Possibly Outdated"

    return "False / No Evidence"



def verify_claim(claim):
    try:
        response = client.search(
            query=claim,
            search_depth="advanced",
            max_results=3,
        )

        results = response.get("results", [])

        combined_content = " ".join([
            result.get("content", "")
            for result in results
        ])

        verdict = classify_claim(claim, combined_content)

        sources = [
            result.get("url", "")
            for result in results
        ]

        return {
            "claim": claim,
            "verdict": verdict,
            "sources": sources,
        }

    except Exception as e:
        return {
            "claim": claim,
            "verdict": f"Error: {str(e)}",
            "sources": [],
        }