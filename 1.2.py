# Name: Vishal Kumar Singh  Roll No: RU-25-11792 Unit: 1  Question: 1.2
# Text forensics and password auditor

text = input("Enter a paragraph: ")
password = input("Enter a password: ")
words = text.split()

print("Word count:", len(words))
print("Sentence count:", sum(text.count(mark) for mark in ".!?"))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in text))
print("Spaces:", text.count(" "))
print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])

# Mask the middle of the paragraph as a simple masked preview.
print("Masked preview:", text[:3] + "*" * max(0, len(text) - 3))

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]
print("Password rule results:", rules)
print("Password strength:", sum(rules), "/ 5")
