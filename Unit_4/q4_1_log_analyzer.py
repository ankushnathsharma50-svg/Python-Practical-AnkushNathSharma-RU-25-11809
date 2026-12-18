# ===============================================================
# Name        : Ankush Nath Sharma
# Roll Number : RU-25-11809
# Section     : 3F
# Unit        : 4
# Question No : 4.1
# Title       : Server Log Analyzer (File Handling)
# ===============================================================
"""Generates server.log (w mode), analyses it (r mode), writes report.txt (w mode)
and appends the execution timestamp to audit.txt (a mode) - all using with statements."""

import os
import re
from collections import Counter
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

LOG_ENTRIES = [
    ("INFO", "Server started on port 8080"),
    ("INFO", "Database connection established"),
    ("INFO", "User login successful for user admin"),
    ("WARNING", "High memory usage detected on server node"),
    ("INFO", "Request received for endpoint /api/products"),
    ("ERROR", "Database query timeout on products table"),
    ("INFO", "User login successful for user guest"),
    ("WARNING", "Disk space below 20 percent on server node"),
    ("INFO", "Cache cleared successfully"),
    ("ERROR", "Failed to send email notification to user"),
    ("INFO", "Request received for endpoint /api/orders"),
    ("WARNING", "Slow response detected for endpoint /api/orders"),
    ("INFO", "User logout successful for user admin"),
    ("ERROR", "Database connection lost on server node"),
    ("INFO", "Database connection established"),
    ("INFO", "Backup job started"),
    ("WARNING", "Backup job took longer than expected"),
    ("INFO", "Backup job completed successfully"),
    ("ERROR", "Payment gateway returned invalid response"),
    ("INFO", "Request received for endpoint /api/payments"),
    ("WARNING", "Multiple failed login attempts for user guest"),
    ("INFO", "User login successful for user manager"),
    ("INFO", "Scheduled cleanup task completed"),
    ("ERROR", "Unhandled exception in request handler"),
    ("INFO", "Server health check passed"),
]

STOP_WORDS = {"on", "for", "the", "in", "to", "of", "a", "and", "than", "is"}
LINE_PATTERN = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARNING|ERROR) (.*)$")


def generate_log():
    start = datetime(2026, 12, 1, 8, 0, 0)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for i, (level, message) in enumerate(LOG_ENTRIES):
            stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{stamp} {level} {message}\n")
    print(f"Generated {LOG_FILE} with {len(LOG_ENTRIES)} entries.")


def analyse_log():
    line_count = word_count = char_count = 0
    severity = Counter()
    words = Counter()
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line_count += 1
            word_count += len(line.split())
            char_count += len(line)
            match = LINE_PATTERN.match(line.strip())
            if match:
                _, level, message = match.groups()
                severity[level] += 1
                for w in re.findall(r"[a-z]+", message.lower()):
                    if w not in STOP_WORDS:
                        words[w] += 1
    return line_count, word_count, char_count, severity, words.most_common(5)


def write_report(stats):
    line_count, word_count, char_count, severity, top_words = stats
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {line_count}\n")
        f.write(f"Total words      : {word_count}\n")
        f.write(f"Total characters : {char_count}\n\n")
        f.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {severity.get(level, 0)}\n")
        f.write("\nTop 5 frequent words (in messages):\n")
        for rank, (word, count) in enumerate(top_words, 1):
            f.write(f"  {rank}. {word:<12} {count}\n")
    print(f"Report written to {REPORT_FILE}")


def append_audit():
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(f"Log analysis executed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    print(f"Audit entry appended to {AUDIT_FILE}")


def main():
    generate_log()
    stats = analyse_log()
    write_report(stats)
    append_audit()
    print("\n--- report.txt ---")
    with open(REPORT_FILE, "r", encoding="utf-8") as f:
        print(f.read())
    print("--- audit.txt ---")
    with open(AUDIT_FILE, "r", encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
