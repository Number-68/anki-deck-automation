import csv
import os

# ==================================================
# CONFIGURATION
# ==================================================

INPUT_CSV = "anatomylist.csv"
OUTPUT_CSV = "Personal_anatomy.csv"

FILE_PREFIX = "00111123_"

BACKGROUND_FILENAME = "male1base.PNG"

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
renamed_files = []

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
    # todo: change the row order so that you don't have to manually align them in anki every single time... 
    # or you can change the shape of the anki. which seems a lot less intricate.
    files = os.listdir(".")

    png_files = {
        file
        for file in files
        if file.lower().endswith(".png")
    }

    #
    # Validate original background
    #

    if BACKGROUND_FILENAME not in png_files:

        missing_backgrounds.append(BACKGROUND_FILENAME)

    else:

        prefixed_background = FILE_PREFIX + BACKGROUND_FILENAME

        # Rename background if needed
        if (
            not BACKGROUND_FILENAME.startswith(FILE_PREFIX)
            and prefixed_background not in png_files
        ):

            os.rename(
                BACKGROUND_FILENAME,
                prefixed_background
            )

            renamed_files.append(
                f"{BACKGROUND_FILENAME} -> {prefixed_background}"
            )

        background_name = prefixed_background

        #
        # Process anatomy overlays
        #

        for original_filename, anatomy_name in anatomy_lookup.items():

            # Validate ORIGINAL filename exists
            if original_filename not in png_files:

                missing_from_csv.append(original_filename)
                continue

            prefixed_overlay = FILE_PREFIX + original_filename

            # Rename overlay if needed
            if (
                not original_filename.startswith(FILE_PREFIX)
                and prefixed_overlay not in png_files
            ):

                os.rename(
                    original_filename,
                    prefixed_overlay
                )

                renamed_files.append(
                    f"{original_filename} -> {prefixed_overlay}"
                )

            writer.writerow([
                anatomy_name,
                background_name,
                prefixed_overlay
            ])

            generated_cards += 1

# ==================================================
# REPORT
# ==================================================

print("=" * 60)
print("SUMMARY")
print("=" * 60)

print(f"\nCards generated: {generated_cards}")

if renamed_files:

    print("\nFiles renamed:")

    for rename in renamed_files:
        print(f"  {rename}")

else:

    print("\nNo files needed renaming.")

if missing_backgrounds:

    print("\nMissing Background Files:")

    for file in sorted(missing_backgrounds):
        print(f"  {file}")

else:

    print("\nBackground found.")

if missing_from_csv:

    print("\nFiles listed in anatomylist.csv but missing from disk:")

    for file in sorted(missing_from_csv):
        print(f"  {file}")

else:

    print("\nAll anatomylist.csv files found.")

print(f"\nCreated: {OUTPUT_CSV}")
print("\nDone.")