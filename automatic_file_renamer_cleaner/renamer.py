import os
import re
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load config
with open(os.path.join(BASE_DIR, "config.json"), "r", encoding="utf-8") as f:
    config = json.load(f)

FOLDER = os.path.join(BASE_DIR, config["folder"])
count = 1

print("Config loaded:", config)
print("Target folder:", FOLDER)
print("-" * 40)

for filename in os.listdir(FOLDER):
    old_path = os.path.join(FOLDER, filename)

    if not os.path.isfile(old_path):
        continue

    name, ext = os.path.splitext(filename)
    clean_name = name

    if config["lowercase"]:
        clean_name = clean_name.lower()

    if config["replace_spaces"]:
        clean_name = clean_name.replace(" ", config["separator"])

    if config["remove_special_chars"]:
        clean_name = re.sub(r'[^a-zA-Z0-9_-]', '', clean_name)

    if config["add_numbering"]:
        number = str(count).zfill(int(config["number_format"]))
        new_name = f"{number}{config['separator']}{clean_name}{ext}"
    else:
        new_name = f"{clean_name}{ext}"

    new_path = os.path.join(FOLDER, new_name)

    if old_path != new_path:
        os.rename(old_path, new_path)
        print(f"Renamed: {filename} → {new_name}")
        count += 1
    else:
        print(f"Skipped (same name): {filename}")

print("Done.")
 