from pathlib import Path
import re

TARGETS = [
    (
        "MANUAL-sv.md",
        Path("docs/sv"),
        [
            "01-kom-igang.md",
            "02-projekt.md",
            "03-diagram.md",
            "04-las-in-diagram-fran-bild-eller-pdf.md",
            "05-omraknare.md",
            "06-pdf-lasaren.md",
            "07-varvraknaren.md",
            "08-dela-och-sakerhetskopiera.md",
            "09-vanliga-fragor.md",
            "10-om-appen.md",
        ],
    ),
    (
        "MANUAL-en.md",
        Path("docs/en"),
        [
            "01-getting-started.md",
            "02-projects.md",
            "03-chart.md",
            "04-import-a-chart-from-an-image-or-pdf.md",
            "05-calculator.md",
            "06-the-pdf-reader.md",
            "07-the-row-counter.md",
            "08-sharing-and-backup.md",
            "09-frequently-asked-questions.md",
            "10-about-the-app.md",
        ],
    ),
]

for manual_file, out_dir, filenames in TARGETS:
    text = Path(manual_file).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(?=## \d+\. )", text)
    sections = [p.strip() + "\n" for p in parts if re.match(r"^## \d+\. ", p)]

    if len(sections) != len(filenames):
        raise SystemExit(
            f"{manual_file}: hittade {len(sections)} avsnitt, väntade {len(filenames)}."
        )

    out_dir.mkdir(parents=True, exist_ok=True)
    for fname, content in zip(filenames, sections):
        (out_dir / fname).write_text(content, encoding="utf-8")
        print(f"Skrev {out_dir / fname}")
