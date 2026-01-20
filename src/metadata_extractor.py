import re
import dateparser

def extract_metadata(text):
    metadata = {}

    expiry_match = re.search(r"expire[s]* on ([\w\s\d]+)", text, re.IGNORECASE)
    if expiry_match:
        metadata["expiry_date"] = str(
            dateparser.parse(expiry_match.group(1))
        )

    metadata["has_indemnity"] = "indemnity" in text.lower()

    term_match = re.search(r"(\d+)\s+days prior", text)
    metadata["termination_days"] = int(term_match.group(1)) if term_match else None

    return metadata
