import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FOLDER = BASE_DIR
OUTPUT_FILE = os.path.join(BASE_DIR, "locations.lua")

lua_lines = []
index = 1

print(f"Script directory: {BASE_DIR}")

for filename in os.listdir(INPUT_FOLDER):
    if not filename.lower().endswith(".json"):
        continue

    file_path = os.path.join(INPUT_FOLDER, filename)
    print(f"Processing {filename}...")

    try:
        with open(file_path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)

        entries = data if isinstance(data, list) else [data]

        for entry in entries:
            x = entry["Coordinates X"]
            y = entry["Coordinates Y"]
            z = entry["Coordinates Z"]
            h = entry["Heading"]

            lua_lines.append(
                f"[{index}] = vector4({x}, {y}, {z}, {h})"
            )
            index += 1

    except Exception as e:
        print(f"Error in {filename}: {e}")


print("Writing output.lua...")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("local locations = {\n")
    for line in lua_lines:
        f.write(f"    {line},\n")
    f.write("}\n\nreturn locations")

print(f"Created locations.lua with {index - 1} entries.")
