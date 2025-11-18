#!/usr/bin/env python3
import csv
import pathlib

BASE_DIR = pathlib.Path(__file__).parent
MARKBOOK = BASE_DIR / "markbook.csv"
PUPILS_ROOT = BASE_DIR / "pupils"
TEMPLATE_FILE = BASE_DIR / "templates" / "boolean_exercise.html"

def main():
    template = TEMPLATE_FILE.read_text(encoding="utf-8")

    with MARKBOOK.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            first = row.get("First name", "").strip()
            last = row.get("Last name", "").strip()
            if not first and not last:
                continue

            pupil_name = f"{first} {last}".strip()
            # Folder name: Bloggs_Alice
            folder_name = f"{last}_{first}".strip().replace(" ", "_")
            if not folder_name:
                continue

            pupil_dir = PUPILS_ROOT / folder_name / "Boolean Logic"
            pupil_dir.mkdir(parents=True, exist_ok=True)

            html_content = template.replace("{pupil_name}", pupil_name)
            out_file = pupil_dir / "logic_exercise_1.html"
            out_file.write_text(html_content, encoding="utf-8")

            print(f"Created {out_file}")

if __name__ == "__main__":
    main()
