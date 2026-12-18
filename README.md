# Python Programming Practical Assignment

| Detail | Value |
|---|---|
| **Name** | Ankush Nath Sharma |
| **Roll Number** | RU-25-11809 |
| **Section** | 3F |
| **Repository** | Python-Practical-AnkushNathSharma-RU-25-11809 |

Two questions are attempted from each of the five units (10 programs in total).

## Questions Attempted

| Unit | Q. No. | Title | File(s) |
|---|---|---|---|
| Unit 1 | Q1.1 | Menu-driven number theory suite (prime factors, Armstrong/Palindrome, GCD/LCM, pyramid) | `Unit_1/q1_1_number_theory_suite.py` |
| Unit 1 | Q1.2 | Paragraph forensics & password strength auditor | `Unit_1/q1_2_text_forensics_password.py` |
| Unit 2 | Q2.1 | Modular retail inventory & billing system | `Unit_2/billing_utils.py`, `Unit_2/q2_1_retail_billing.py` |
| Unit 2 | Q2.3 | Scientific calculator with custom exception & history | `Unit_2/q2_3_scientific_calculator.py` |
| Unit 3 | Q3.1 | Banking system (`BankAccount` class) | `Unit_3/q3_1_banking_system.py` |
| Unit 3 | Q3.2 | Employee payroll (inheritance & polymorphism) | `Unit_3/q3_2_employee_payroll.py` |
| Unit 4 | Q4.1 | Server log analyzer (file handling) | `Unit_4/q4_1_log_analyzer.py` |
| Unit 4 | Q4.2 | CSV to JSON / XML / HTML ETL pipeline | `Unit_4/q4_2_data_etl.py` |
| Unit 5 | Q5.1 | Sales data cleaning with Pandas | `Unit_5/q5_1_sales_cleaning.py` |
| Unit 5 | Q5.3 | Executive dashboard with Matplotlib | `Unit_5/q5_3_executive_dashboard.py` |

## How to Run

Python 3.9+ is required. Units 1-4 use only the standard library. Unit 5 needs:

```bash
pip install -r requirements.txt
```

Run any program from the repository root, for example:

```bash
python Unit_1/q1_1_number_theory_suite.py
python Unit_2/q2_1_retail_billing.py     # run from anywhere; billing_utils.py sits beside it
python Unit_4/q4_1_log_analyzer.py       # generates server.log, report.txt, audit.txt
python Unit_5/q5_3_executive_dashboard.py  # saves dashboard.png
```

Unit 4 and Unit 5 programs generate their own sample data and output files
(`server.log`, `report.txt`, `audit.txt`, `students.csv/json/xml/html`, `dashboard.png`)
next to the script.

## Folder Structure

```
Python-Practical-AnkushNathSharma-RU-25-11809/
├── README.md
├── requirements.txt
├── Unit_1/   (Q1.1, Q1.2)
├── Unit_2/   (Q2.1 + billing_utils, Q2.3)
├── Unit_3/   (Q3.1, Q3.2)
├── Unit_4/   (Q4.1, Q4.2 + generated files)
└── Unit_5/   (Q5.1, Q5.3 + dashboard.png)
```
