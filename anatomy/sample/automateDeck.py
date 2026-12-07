import csv
import os

# Configuration
INPUT_CSV = "anatomylist.csv"
OUTPUT_CSV = "anki_import.csv"
BACKGROUND_IMAGE = "Background.PNG"

# Track files
referenced_pngs = set()
generated_cards = 0
missing_files = set()

# Find all PNG files in the current folder
folder_files = {
    file
    for file in os.listdir(".")
    if file.lower().endswith(".png")
}

# Create the Anki import CSV
with open(INPUT_CSV, newline="", encoding="utf-8") as infile, \
     open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Header row
    writer.writerow(["Name", "Base", "Overlay"])

    for row in reader:

        # Skip malformed rows
        if len(row) < 2:
            continue

        name = row[0].strip()
        overlay = row[1].strip()

        referenced_pngs.add(overlay)

        # Only create a card if the PNG exists
        if overlay in folder_files:

            writer.writerow([
                name,
                BACKGROUND_IMAGE,
                overlay
            ])

            generated_cards += 1

        else:
            missing_files.add(overlay)

# Find PNGs that exist but aren't referenced
used_files = referenced_pngs | {BACKGROUND_IMAGE}
unused_files = folder_files - used_files

# Results
print("=" * 50)
print("SUMMARY")
print("=" * 50)

print(f"\nCards generated: {generated_cards}")

if missing_files:
    print("\nMissing PNGs:")
    for file in sorted(missing_files):
        print(f"  {file}")
else:
    print("\nNo missing PNGs.")

if unused_files:
    print("\nUnused PNGs:")
    for file in sorted(unused_files):
        print(f"  {file}")
else:
    print("\nNo unused PNGs.")

print(f"\nCreated: {OUTPUT_CSV}")
print("\nDone.")