from dotenv import load_dotenv
import os
from pathlib import Path
import pandas as pd

load_dotenv()

lines_dir = os.getenv("LINES_DIR")
files = list(Path(lines_dir).glob("*.parquet"))

files = sorted(files)
# print(len(files))

first = pd.read_parquet(files[0])
# print(first)
# print(first.shape)

first["image_size"] = first["image"].str.len()


# print(first.iloc[0])

# print("--------------")

# print(first["status"].value_counts())

# print("--------------")

# print(first["kind"].value_counts())

diff = first[first["text"] != first["hyp"]]

# print("--------------")

# print(diff.shape)

print(diff.head(10))

data_path = "./data/samples"
Path(data_path).mkdir(parents=True, exist_ok=True)

for i in range(10):
    row = diff.iloc[i]
    index = diff.index[i]

    path = f"{data_path}/{index}_{row["status"]}.webp"
    with open(path,"wb") as f:

        f.write(row["image"])
