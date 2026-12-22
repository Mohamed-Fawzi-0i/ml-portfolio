"""Turn UCI's auto-mpg.data into a clean CSV. Run once; the CSV is committed."""
import csv, io, urllib.request

URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/auto-mpg/auto-mpg.data"
ORIGIN = {"1": "usa", "2": "europe", "3": "japan"}
COLS = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "name"]

raw = urllib.request.urlopen(URL).read().decode("utf-8")
rows = []
for line in raw.splitlines():
    parts = line.split("\t")                     # last field is the quoted car name
    if len(parts) < 2:
        continue
    nums = parts[0].split()
    name = parts[1].strip().strip('"')
    hp = "" if nums[3] == "?" else float(nums[3])  # 6 cars have unknown horsepower
    rows.append([float(nums[0]), int(float(nums[1])), float(nums[2]), hp,
                 float(nums[4]), float(nums[5]), int(nums[6]),
                 ORIGIN[nums[7]], name])

with open("data/auto-mpg.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(COLS)
    w.writerows(rows)
print(f"wrote data/auto-mpg.csv with {len(rows)} rows")
