ALU Regex Data Extraction and Validation Project

Project Overview

This project is a simple Python program that uses Regular Expressions (Regex) to extract and validate information from raw text.

The program simulates real-world data that might come from emails, logs, forms, or external systems. The text contains mixed information such as emails, phone numbers, URLs, credit card numbers, and unsafe input.

The goal of this project is to:

* Extract useful data using Regex
* Validate specific email formats (ALU emails)
* Handle messy and real-world input
* Detect unsafe or suspicious text
* Save results in a structured JSON file

Project Structure

The project is organized as follows:

alu-regex-data-extraction_yourgithubusername/

input/
raw-text.txt

src/
main.py

output/
sample-output.json

README.md

Folder Explanation

input/
This folder contains the raw text file. It has messy real-world data such as emails, phone numbers, URLs, and test payment information.

src/
This folder contains the Python code. The file main.py reads the text, applies regex patterns, extracts data, validates it, and produces output.

output/
This folder contains the final result file in JSON format. It is generated after running the program.

How the Program Works

Step 1: Read the Input File
The program opens the raw-text.txt file and reads all the text inside it.

Step 2: Define Regex Patterns
Regex patterns are created to find:

* Emails
* URLs
* Phone numbers
* Credit card numbers

These patterns help the program locate specific information inside the text.

Step 3: Extract Data
The program uses regex functions to search through the text and extract matching values.

Step 4: Validate ALU Emails
The program checks if emails belong to ALU by looking for these domains:

* @alueducation.com
* @alumni.alueducation.com
* @si.alueducation.com

Only emails matching these domains are grouped separately.

Step 5: Security Checks
The program looks for suspicious patterns such as:

* <script>

* DROP TABLE
* DELETE FROM
* javascript:

These are flagged as unsafe input.

Step 6: Protect Sensitive Data
Credit card numbers are masked before being shown. Only the last 4 digits are visible to protect sensitive information.

Example:
Original: 4111 1111 1111 1111
Masked: **** **** **** 1111

Step 7: Remove Duplicates
The program removes repeated values to keep the output clean.

Step 8: Save Output
All extracted and processed data is saved into a JSON file called sample-output.json.

Data Extracted

The program extracts:

* Email addresses
* URLs
* Phone numbers
* Credit card numbers

Regex Patterns Used

Email Pattern
Used to find valid email addresses with normal formats.

\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+.[a-zA-Z]{2,}\b

URL Pattern
Used to find website links starting with http, https, or [www](http://www).

(https?://[^\s]+|[www.[^\s]+](http://www.[^\s]+))

Phone Number Pattern
Used to find international and formatted phone numbers.

(+\d{1,3}\s?\d{3}\s?\d{3}\s?\d{3}|(\d{3})\s?\d{3}-\d{4})

Credit Card Pattern
Used to find credit card numbers written with spaces or dashes.

\b(?:\d{4}[- ]?){3}\d{4}\b

Security Considerations

The program does not trust input automatically.

It checks for:

* Script injection attempts
* SQL injection patterns
* Unsafe JavaScript code

Sensitive information like credit card numbers is hidden using masking.

How to Run the Program

Step 1
Open a terminal inside the src folder.

Step 2
Run this command:

python main.py

Step 3
Check the output folder for sample-output.json.

Conclusion

This project shows how Regex can be used to extract useful information from messy text. It also shows how to validate data, detect unsafe input, and protect sensitive information.

