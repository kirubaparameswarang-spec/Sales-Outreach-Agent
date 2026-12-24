
import re

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "is", "are",
    "was", "were", "be", "been", "being", "to", "of",
    "in", "on", "at", "for", "with", "by", "from",
    "as", "it", "its", "this", "that", "their", "they",
    "we", "our", "you", "your", "i", "me", "my",
    "has", "have", "had", "will", "would", "could",
    "can", "may", "might", "about", "which", "who",
    "what", "when", "where", "how", "also",
    "addressed", "contact", "name", "mentioned",
    "used", "research", "notes", "reference",
    "industry", "technology", "software",
    "pitch", "operational", "efficiency",
    "business", "company", "solutions",
    "linked", "fixed", "included", "provided",
    "help", "helps", "improve", "through",
    "intelligent", "powered"
}


def extract_keywords(text):
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    return {word for word in words if word not in STOP_WORDS}


def check_grounding(
    email,
    research_notes,
    contact_name=None,
    company=None
):
    research_keywords = extract_keywords(research_notes)

    if not research_keywords:
        return False, "No research notes available."

    contact_keywords = (
        extract_keywords(contact_name)
        if contact_name else set()
    )

    company_keywords = (
        extract_keywords(company)
        if company else set()
    )

    for point in email.personalisation_points:

        point_keywords = extract_keywords(point)

        point_keywords -= contact_keywords
        point_keywords -= company_keywords
        # Accept exact phrases directly supported by research.
        normalized_point = re.sub(
            r"\s+", " ",
            re.sub(r"[^\w\s]", "", point.lower())
        ).strip()

        normalized_research = re.sub(
            r"\s+", " ",
            re.sub(r"[^\w\s]", "", research_notes.lower())
        ).strip()

        if normalized_point and normalized_point in normalized_research:
            continue

        # Ignore generic or metadata-only points.
        if not point_keywords:
            continue

        overlap = point_keywords.intersection(research_keywords)

        if len(overlap) < 2:
            return False, (
                f"Unsupported personalisation point: {point}"
            )

    return True, "Personalisation points are grounded in research."
