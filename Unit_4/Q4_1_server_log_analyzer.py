# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 4 | Question: 4.1
# Creates server.log, analyzes it, writes report.txt and appends audit.txt.

from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-12-01 09:00:01 INFO Server started successfully",
    "2026-12-01 09:02:14 INFO User login completed",
    "2026-12-01 09:03:20 WARNING High memory usage detected",
    "2026-12-01 09:05:10 ERROR Database connection failed",
    "2026-12-01 09:06:11 INFO Retrying database connection",
    "2026-12-01 09:07:12 INFO Database connection restored",
    "2026-12-01 09:10:00 WARNING Disk space is low",
    "2026-12-01 09:11:01 INFO Backup process started",
    "2026-12-01 09:12:02 INFO Backup process completed",
    "2026-12-01 09:15:03 ERROR Payment service timeout",
    "2026-12-01 09:16:04 INFO Payment service restarted",
    "2026-12-01 09:18:05 WARNING Multiple failed login attempts",
    "2026-12-01 09:20:06 INFO User logout completed",
    "2026-12-01 09:22:07 INFO Scheduled task executed",
    "2026-12-01 09:24:08 ERROR File not found",
    "2026-12-01 09:25:09 INFO File upload completed",
    "2026-12-01 09:27:10 WARNING CPU usage is high",
    "2026-12-01 09:29:11 INFO Health check passed",
    "2026-12-01 09:30:12 INFO Server response normal",
    "2026-12-01 09:31:13 ERROR Unexpected application error"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = Counter()
word_counts = Counter()
for line in lines:
    match = re.search(r'\b(INFO|WARNING|ERROR)\b', line)
    if match:
        severity[match.group(1)] += 1
    words = re.findall(r"[A-Za-z']+", line.lower())
    word_counts.update(words)

total_words = sum(word_counts.values())
total_chars = sum(len(line) for line in lines)
top_words = word_counts.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    "",
    "Severity counts:"
]
for level in ("INFO", "WARNING", "ERROR"):
    report.append(f"{level}: {severity[level]}")
report += ["", "Top 5 frequent words:"]
report += [f"{word}: {count}" for word, count in top_words]

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt.")
