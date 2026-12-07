import csv
import os

# ==================================================
# CONFIGURATION
# ==================================================

INPUT_CSV = "anatomylist.csv"
OUTPUT_CSV = "Personal_anatomy.csv"
ROOT_FOLDER = "binofcards"
BACKGROUND_FILENAME = "Background.PNG"

# ==================================================
# LOAD LOOKUP TABLE
# filename -> anatomy name
# ==================================================

anatomy_lookup = {}

with open(INPUT_CSV, newline="", encoding="utf-8") as infile:

    reader = csv.reader(infile)

    for row in reader:

        if len(row) < 2:
            continue

        anatomy_name = row[0].strip()
        filename = row[1].strip()

        anatomy_lookup[filename] = anatomy_name

# ==================================================
# TRACKING
# ==================================================

generated_cards = 0

missing_from_csv = []
missing_backgrounds = []

# ==================================================
# CREATE ANKI CSV
# ==================================================

with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as outfile:

    writer = csv.writer(outfile)

    writer.writerow([
        "Name",
        "Base",
        "Overlay"
    ])

    # Visit every subfolder beneath binofcards
    for root, dirs, files in os.walk(ROOT_FOLDER):

        png_files = [
            file
            for file in files
            if file.lower().endswith(".png")
        ]

        if not png_files:
            continue

        # Find this folder's background
        background = None

        for file in png_files:

            if file.lower() == BACKGROUND_FILENAME.lower():
                background = file
                break

        if background is None:
            missing_backgrounds.append(root)
            continue

        background_path = os.path.join(
            root,
            background
        ).replace("\\", "/")

        # Process every overlay in the folder
        for file in png_files:

            # Skip the background itself
            if file.lower() == BACKGROUND_FILENAME.lower():
                continue

            # Overlay must exist in anatomylist.csv
            if file not in anatomy_lookup:

                missing_from_csv.append(
                    os.path.join(root, file)
                    .replace("\\", "/")
                )

                continue

            anatomy_name = anatomy_lookup[file]

            overlay_path = os.path.join(
                root,
                file
            ).replace("\\", "/")

            writer.writerow([
                anatomy_name,
                background_path,
                overlay_path
            ]) 
            todo: 
            # change this order to match the card format in anki.

            generated_cards += 1

# ==================================================
# REPORT
# ==================================================

print("=" * 60)
print("SUMMARY")
print("=" * 60)

print(f"\nCards generated: {generated_cards}")

if missing_backgrounds:

    print("\nFolders missing Background.PNG:")

    for folder in sorted(missing_backgrounds):
        print(f"  {folder}")

else:
    print("\nNo missing backgrounds.")

if missing_from_csv:

    print("\nPNGs not found in anatomylist.csv:")

    for file in sorted(missing_from_csv):
        print(f"  {file}")

else:
    print("\nAll PNGs matched anatomylist.csv.")

print(f"\nCreated: {OUTPUT_CSV}")
print("\nDone.")