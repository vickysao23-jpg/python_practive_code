# Name: Vicky Sao
# Roll No: RU-25-10713
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime
import re

# Step 1: Create server log file
logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User logged in",
    "2026-12-01 09:10:00 WARNING High memory usage",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Database reconnected",
    "2026-12-01 09:25:00 INFO Request processed",
    "2026-12-01 09:30:00 WARNING CPU usage high",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 INFO User logged out",
    "2026-12-01 09:50:00 WARNING Disk space low",
    "2026-12-01 09:55:00 ERROR Network failure",
    "2026-12-01 10:00:00 INFO Server running",
    "2026-12-01 10:05:00 INFO New user registered",
    "2026-12-01 10:10:00 ERROR Access denied",
    "2026-12-01 10:15:00 WARNING Slow response",
    "2026-12-01 10:20:00 INFO Update completed",
    "2026-12-01 10:25:00 INFO Connection stable",
    "2026-12-01 10:30:00 ERROR Login failed",
    "2026-12-01 10:35:00 INFO Server stopped"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

print("Server log file created successfully!")

# Step 2: Read log file
with open("server.log", "r") as file:
    content = file.read()

# Step 3: Calculate statistics
lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_chars = len(content)

info = 0
warning = 0
error = 0

for line in lines:
    if " INFO " in line:
        info += 1
    elif " WARNING " in line:
        warning += 1
    elif " ERROR " in line:
        error += 1

# Step 4: Find top 5 frequent words
words = re.findall(r"\b\w+\b", content.lower())

counter = Counter(words)

top_words = counter.most_common(5)

# Step 5: Display report
print("\n===== LOG ANALYSIS REPORT =====")

print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_chars)

print("INFO Messages:", info)
print("WARNING Messages:", warning)
print("ERROR Messages:", error)

print("\nTop 5 Frequent Words:")

for word, count in top_words:
    print(word, ":", count)

# Step 6: Write report.txt
with open("report.txt", "w") as file:

    file.write("===== SERVER LOG REPORT =====\n")

    file.write("Total Lines: " + str(total_lines) + "\n")
    file.write("Total Words: " + str(total_words) + "\n")
    file.write("Total Characters: " + str(total_chars) + "\n")

    file.write("INFO: " + str(info) + "\n")
    file.write("WARNING: " + str(warning) + "\n")
    file.write("ERROR: " + str(error) + "\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(word + " : " + str(count) + "\n")

# Step 7: Append timestamp in audit.txt
with open("audit.txt", "a") as file:

    file.write(
        "Program executed at: "
        + str(datetime.now())
        + "\n"
    )

print("\nReport saved in report.txt")
print("Execution time saved in audit.txt")