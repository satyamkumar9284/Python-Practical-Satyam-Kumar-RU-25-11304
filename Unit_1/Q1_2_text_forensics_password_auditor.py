# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 1 | Question: 1.2
# Text forensics report and password policy auditor.

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]
upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper, "| Lowercase:", lower, "| Digits:", digits)
print("Special symbols:", special, "| Spaces:", spaces)
palindromes = [w for w in words if len(w) > 1 and w.lower().strip(".,!?;:") == w.lower().strip(".,!?;:")[::-1]]
print("Palindrome words:", palindromes or "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask an email-like string or phone-like digit sequence in the paragraph.
masked = paragraph
import re
masked = re.sub(r'[\w.-]+@[\w.-]+\.\w+', lambda m: m.group(0)[:2] + "***@" + m.group(0).split("@")[-1], masked)
masked = re.sub(r'\b\d{10}\b', lambda m: "******" + m.group(0)[-4:], masked)
print("Masked preview:", masked)

rules = {
    "Length >= 10": len(password) >= 10,
    "Mixed uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "Contains no spaces": not any(c.isspace() for c in password)
}
print("\n--- PASSWORD AUDIT ---")
for rule, passed in rules.items():
    print(f"{rule}: {'PASS' if passed else 'FAIL'}")
score = sum(rules.values())
levels = ["Very weak", "Weak", "Fair", "Good", "Strong", "Very strong"]
print(f"Strength score: {score}/5 ({levels[score]})")
