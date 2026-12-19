# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 1 | Question: 1.2
import re


def audit_text_and_password(paragraph, password):
    words = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    symbols = len(paragraph) - (upper + lower + digits + spaces)

    cleaned_words = [w.strip(".,!?;:\"'()[]{}").lower() for w in words]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w == w[::-1]]
    reversed_words = [w[::-1] for w in words]

    masked_preview = re.sub(
        r"[\w.+-]+@[\w-]+\.[\w.-]+",
        lambda m: m.group(0)[0] + "***@" + m.group(0).split("@")[1],
        paragraph,
    )
    masked_preview = re.sub(
        r"\b\d{6,}\d{4}\b",
        lambda m: "******" + m.group(0)[-4:],
        masked_preview,
    )

    rules = {
        "length>=10": len(password) >= 10,
        "mixed_case": any(c.islower() for c in password) and any(c.isupper() for c in password),
        "has_digit": any(c.isdigit() for c in password),
        "has_symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "no_spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())

    print(f"Words: {len(words)} | Sentences: {len(sentences)}")
    print(
        f"Chars -> Upper: {upper}, Lower: {lower}, Digits: {digits}, "
        f"Symbols: {symbols}, Spaces: {spaces}"
    )
    print(f"Palindromes: {palindromes}")
    print(f"Reversed words: {' '.join(reversed_words)}")
    print(f"Masked preview: {masked_preview}")
    print(f"Password score: {score}/5 | Rules: {rules}")


if __name__ == "__main__":
    sample_para = "Madam saw civic data. Contact test@example.com or 9876543210."
    sample_pwd = "Secur3#Pass9"
    audit_text_and_password(sample_para, sample_pwd)