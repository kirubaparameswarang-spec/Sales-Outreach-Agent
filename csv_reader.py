
import csv
import re


CSV_FILE = "prospects.csv"

REQUIRED_FIELDS = [
    "company",
    "contact_name",
    "email",
    "industry",
    "size"
]

EMAIL_PATTERN = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"


def validate_prospect(row):
    # Check required fields
    for field in REQUIRED_FIELDS:
        if not row.get(field, "").strip():
            return False, f"Missing required field: {field}"

    # Validate email
    email = row["email"].strip()

    if not re.match(EMAIL_PATTERN, email):
        return False, "Invalid email address"

    return True, "Valid"


def read_prospects():
    valid_prospects = []
    invalid_count = 0

    with open(CSV_FILE, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            is_valid, message = validate_prospect(row)

            if is_valid:
                valid_prospects.append(row)
            else:
                invalid_count += 1
                print(
                    f"Invalid row {row_number}: "
                    f"{row} | Reason: {message}"
                )

    print(
        f"\nLoaded {len(valid_prospects)} prospects "
        f"({invalid_count} invalid row skipped)"
    )

    return valid_prospects


if __name__ == "__main__":
    prospects = read_prospects()
