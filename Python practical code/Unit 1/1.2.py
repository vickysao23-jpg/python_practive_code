# Name:Vicky Sao
# Roll No: RU-25-10713
# Unit: 1
# Question: 1.2

text = input("Enter a paragraph: ")

password = input("Enter a password: ")

# Word and sentence count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n===== TEXT REPORT =====")
print("Word Count:", len(words))
print("Sentence Count:", sentences)

# Character breakdown
upper = lower = digit = special = space = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digit)
print("Special Symbols:", special)
print("Spaces:", space)

# Palindrome words
print("\nPalindrome Words:")
for word in words:
    clean = word.strip(".,!?;:")
    if len(clean) > 1 and clean.lower() == clean[::-1].lower():
        print(clean)

# Reverse each word
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked Preview:")
masked = text[:3] + "*" * max(0, len(text) - 3)
print(masked)

# Password checking
score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n===== PASSWORD REPORT =====")
print("Password Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")