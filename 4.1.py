# Name: Vishal Kumar Singh  Roll No: RU-25-11792  Unit: 4  Question: 4.1
# Multi-file log analyzer and report generator

from collections import Counter
from datetime import datetime

levels = ["INFO", "WARNING", "ERROR"]
with open("server.log", "w") as file:
    for i in range(20):
        level = levels[i % 3]
        file.write(f"2026-12-18 10:{i:02d}:00 {level} Server request message {i}\n")

with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", len(content))

for level in levels:
    print(level + ":", sum(level in line for line in lines))

top_words = Counter(word.strip(".,:") for word in words).most_common(5)
print("Top 5 words:", top_words)

with open("report.txt", "w") as file:
    file.write("SERVER LOG REPORT\n")
    file.write(f"Lines: {len(lines)}\nWords: {len(words)}\nCharacters: {len(content)}\n")
    for level in levels:
        file.write(f"{level}: {sum(level in line for line in lines)}\n")
    file.write(f"Top words: {top_words}\n")

with open("audit.txt", "a") as file:
    file.write("Executed: " + str(datetime.now()) + "\n")

print("Created server.log, report.txt and updated audit.txt")
