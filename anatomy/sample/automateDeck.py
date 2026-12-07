import csv
import os

INPUT_CSV = "anatomylist.csv"
OUTPUT_CSV = "anki_import.csv"
BACKGROUND_IMAGE = "Background.PNG"

# PNGs referenced by the source CSV
csv_files = set()

# PNGs actually found in the folder
folder_files = {
    file
    for file in os.listdir(".")
    if file.lower().endswith(".png")
}

# Create the Anki CSV
with open(INPUT_CSV, newline="", encoding="utf-8") as infile, \
     open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Anki fields
    writer.writerow(["Name", "Base", "Overlay"])

    for row in reader:

        # Skip malformed rows
        if len(row) < 2:
            continue

        name = row[0].strip()
        overlay = row[1].strip()

        csv_files.add(overlay)

        # Write the row Anki will import
        writer.writerow([
            name,
            BACKGROUND_IMAGE,
            overlay,
        ])

# Check for missing files
missing_files = csv_files - folder_files

# Ignore Background.PNG when looking for unused files
used_files = csv_files | {BACKGROUND_IMAGE}

unused_files = folder_files - used_files

print("=" * 50)
print("SUMMARY")
print("=" * 50)

print(f"\nCards generated: {len(csv_files)}")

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