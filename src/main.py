import re
import json


# READ INPUT FILE


# Open and read the raw text file
with open("../input/raw-text.txt", "r", encoding="utf-8") as file:
    text = file.read()


# REGEX PATTERNS

# EMAIL REGEX
# Matches common valid emails
email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'


# URL REGEX
# Matches http, https and www links
url_pattern = r'(https?://[^\s]+|www\.[^\s]+)'


# PHONE NUMBER REGEX
# Matches international and formatted numbers
phone_pattern = r'(\+\d{1,3}\s?\d{3}\s?\d{3}\s?\d{3}|\(\d{3}\)\s?\d{3}-\d{4})'


# CREDIT CARD REGEX
# Matches Visa and Mastercard style numbers
card_pattern = r'\b(?:\d{4}[- ]?){3}\d{4}\b'


# EXTRACTION OF DATA


emails = re.findall(email_pattern, text)
urls = re.findall(url_pattern, text)
phones = re.findall(phone_pattern, text)
cards = re.findall(card_pattern, text)


# VALIDATE ALU EMAILS

alu_official = []
alu_alumni = []
alu_si = []

for email in emails:

    # Official ALU emails
    if email.endswith("@alueducation.com"):
        alu_official.append(email)

    # Alumni emails
    if email.endswith("@alumni.alueducation.com"):
        alu_alumni.append(email)

    # SI emails
    if email.endswith("@si.alueducation.com"):
        alu_si.append(email)


# SECURITY CHECKS


# Detect suspicious content
suspicious_patterns = [
    r'<script>',
    r'DROP TABLE',
    r'DELETE FROM',
    r'javascript:'
]

unsafe_content = []

for pattern in suspicious_patterns:
    found = re.findall(pattern, text, re.IGNORECASE)

    if found:
        unsafe_content.extend(found)


# MASK CREDIT CARD NUMBERS


# Protect sensitive data
masked_cards = []

for card in cards:

    # Remove spaces and dashes
    clean_card = re.sub(r'[- ]', '', card)

    # Show only last 4 digits
    masked = "**** **** **** " + clean_card[-4:]

    masked_cards.append(masked)



# REMOVE DUPLICATES


emails = list(set(emails))
urls = list(set(urls))
phones = list(set(phones))
masked_cards = list(set(masked_cards))



# STORE RESULTS


results = {
    "emails": emails,
    "alu_official_emails": alu_official,
    "alu_alumni_emails": alu_alumni,
    "alu_si_emails": alu_si,
    "urls": urls,
    "phone_numbers": phones,
    "credit_cards_masked": masked_cards,
    "unsafe_content_detected": unsafe_content
}



# PRINT RESULTS


print(json.dumps(results, indent=4))



# SAVE OUTPUT FILE


with open("../output/sample-output.json", "w") as output_file:
    json.dump(results, output_file, indent=4)


print("\nResults saved to sample-output.json")