from dotenv import load_dotenv
import os
import json
from pathlib import Path
import collections

load_dotenv()

docs_dir = os.getenv("DOCS_DIR")

count = 0
ktype_counter = collections.Counter()
empty_counter = collections.Counter()

# json.load(file_path)
for file_path in Path(docs_dir).glob("*.json"):
    count += 1
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    for key, value in data["detail"].items():
        ktype_counter[(key, type(value).__name__)] += 1
        if value in ("", [], {}):
            empty_counter[key] += 1


print(f"Files: {count}")

grouped = collections.defaultdict(list)

for (key, type_name), total in ktype_counter.items():
    grouped[key].append(f"{type_name}: {total}")


for key, types_list  in sorted(grouped.items()):
    print(f"{key} -> {', '.join(types_list)}")
    if empty_counter[key]:
            print(f"    empty = {empty_counter[key]}")
