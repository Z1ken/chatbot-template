import re

REVIEW_KEYWORDS = [
    "loan",
    "credit",
    "mortgage",
    "investment",
    "financial decision",
    "fire employee",
    "terminate employee",
    "medical diagnosis",
    "legal decision"
]


def requires_human_review(text):
    return any(
        re.search(r"\b" + re.escape(keyword) + r"\b", text.lower())
        for keyword in REVIEW_KEYWORDS
    )


def get_review_status(text):
    if requires_human_review(text):
        return "PENDING_REVIEW"
    return "APPROVED"
