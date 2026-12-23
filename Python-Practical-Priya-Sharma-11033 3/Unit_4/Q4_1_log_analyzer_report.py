# Name: Priya Sharma
# Roll Number: 11033
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:10 INFO User login successful",
    "2026-12-01 09:05:12 WARNING High memory usage detected",
    "2026-12-01 09:06:20 ERROR Database connection failed",
    "2026-12-01 09:07:30 INFO Retrying database connection",
    "2026-12-01 09:08:40 INFO Database connection restored",
    "2026-12-01 09:10:00 WARNING Disk space is running low",
    "2026-12-01 09:12:15 INFO Backup process started",
    "2026-12-01 09:14:22 INFO Backup process completed",
    "2026-12-01 09:16:00 ERROR Invalid request received",
    "2026-12-01 09:18:10 INFO Request processed",
    "2026-12-01 09:20:00 WARNING Slow response time",
    "2026-12-01 09:22:30 INFO Cache refreshed",
    "2026-12-01 09:24:00 INFO User logout successful",
    "2026-12-01 09:26:15 ERROR File not found",
    "2026-12-01 09:28:00 INFO New session created",
    "2026-12-01 09:30:45 WARNING CPU usage is high",
    "2026-12-01 09:32:10 INFO Scheduled task completed",
    "2026-12-01 09:34:20 INFO Server health check passed",
    "2026-12-01 09:36:00 ERROR Service unavailable"
]

# Write mode: create the sample log file.
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

# Read mode: analyze the log.
with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()
for line in lines:
    parts = line.strip().split()
    if len(parts) >= 3 and parts[2] in severity:
        severity[parts[2]] += 1
    word_counter.update(word.lower() for word in parts[3:])

total_words = sum(len(line.split()) for line in lines)
total_chars = sum(len(line) for line in lines)
top_words = word_counter.most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_chars}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "",
    "Top 5 frequent message words:"
]
report.extend(f"{word}: {count}" for word, count in top_words)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# Append mode: keep a record of each execution.
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt.")
