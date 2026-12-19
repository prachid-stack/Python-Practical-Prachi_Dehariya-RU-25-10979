# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
from pathlib import Path


def run_log_analyzer():
    base_dir = Path(__file__).parent
    levels = ["INFO", "WARNING", "ERROR"]

    log_lines = [
        f"2026-12-19 10:{i:02d}:00 [{levels[i % 3]}] server timeout retry msg #{i}\n"
        for i in range(1, 25)
    ]
    log_path = base_dir / "server.log"
    log_path.write_text("".join(log_lines), encoding="utf-8")

    content = log_path.read_text(encoding="utf-8")
    level_counts = Counter({lvl: content.count(f"[{lvl}]") for lvl in levels})
    word_counts = Counter(
        word.strip("[]#:").lower()
        for word in content.split()
        if word.strip("[]#:").isalpha()
    )

    report_path = base_dir / "report.txt"
    report_text = (
        f"Lines: {len(content.splitlines())}\n"
        f"Words: {len(content.split())}\n"
        f"Characters: {len(content)}\n"
        f"Levels: {dict(level_counts)}\n"
        f"Top 5 words: {word_counts.most_common(5)}\n"
    )
    report_path.write_text(report_text, encoding="utf-8")

    audit_path = base_dir / "audit.txt"
    with audit_path.open("a", encoding="utf-8") as audit_file:
        audit_file.write(f"{datetime.now().isoformat()} - Log analysis completed\n")

    print("Generated:", log_path.name, report_path.name, audit_path.name)


if __name__ == "__main__":
    run_log_analyzer()