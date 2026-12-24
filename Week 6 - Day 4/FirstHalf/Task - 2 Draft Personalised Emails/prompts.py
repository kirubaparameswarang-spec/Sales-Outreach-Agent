
COMPANY_PITCH = (
    "We help businesses improve operational efficiency "
    "through intelligent AI-powered automation solutions."
)


def build_email_prompt(
    contact_name,
    company,
    industry,
    research_notes
):
    return f"""
You are a professional B2B sales outreach email writer.

Write a personalised sales outreach email.

PROSPECT DETAILS:
Contact Name: {contact_name}
Company: {company}
Industry: {industry}

RESEARCH NOTES:
{research_notes}

FIXED COMPANY PITCH:
{COMPANY_PITCH}

STRICT RULES:
1. Address the contact by their name.
2. Use the research notes to personalise the email.
3. Include the fixed company pitch naturally in the body.
4. Never invent company facts, achievements, statistics,
   partnerships, products, or business activities.
5. Every company-specific factual claim must be supported
   by the research notes.
6. Keep the email professional, friendly and concise.
7. Do not include the fixed company pitch in
   personalisation_points.
8. Do not include the contact name, company name alone,
   or industry label as a personalisation point.
9. personalisation_points must contain only meaningful,
   prospect-specific facts supported by the research notes.
10. Do not add unsupported claims just to make the email
    sound more personalised.

Return valid JSON with these fields:
- subject
- body
- personalisation_points
- subject_a
- subject_b
"""
