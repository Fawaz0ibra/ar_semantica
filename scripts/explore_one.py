from dotenv import load_dotenv
import os
import json

load_dotenv()

docs_dir = os.getenv("DOCS_DIR")

file_path = f"{docs_dir}/00003910e78832dd.json"

# json.load(file_path)
with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)


print("\n")
print("List")
print("\n")
print(data["list"])
print("\n")
print("\n")
print("Fetch")
print("\n")
print(data["fetch"])
print("\n")
print("\n")
print("Details")
print("\n")
print(data["detail"])
print("\n")


for i in data["detail"]:
    print(type(data["detail"][i]).__name__)
    print(str(data["detail"][i] )[:60])
    print("\n")
