import requests
import pandas as pd
import matplotlib.pyplot as plt

SPECIES = "Passer domesticus"   # change to your species
COUNTRY = "UZ"                  # 2-letter country code, change to yours
MAX_RECORDS = 3000

# Step 1: GBIF identifies species by a numeric key
match = requests.get(
    "https://api.gbif.org/v1/species/match",
    params={"name": SPECIES},
).json()
taxon_key = match["usageKey"]
print("Taxon key:", taxon_key, "| matched:", match["scientificName"])

# Step 2: download occurrence records, 300 per request
rows, offset = [], 0
while len(rows) < MAX_RECORDS:
    r = requests.get(
        "https://api.gbif.org/v1/occurrence/search",
        params={
            "taxonKey": taxon_key,
            "country": COUNTRY,
            "hasCoordinate": "true",
            "hasGeospatialIssue": "false",
            "limit": 300,
            "offset": offset,
        },
    ).json()
    rows.extend(r["results"])
    if r["endOfRecords"]:
        break
    offset += 300

# Step 3: keep only the columns we need
df = pd.DataFrame(rows)
cols = ["decimalLatitude", "decimalLongitude", "eventDate",
        "year", "basisOfRecord", "coordinateUncertaintyInMeters", "datasetName"]
df = df[[c for c in cols if c in df.columns]]
print("Raw records:", len(df))

# Step 4: basic cleaning
df = df.dropna(subset=["decimalLatitude", "decimalLongitude"])
df = df.drop_duplicates(subset=["decimalLatitude", "decimalLongitude", "eventDate"])
df = df[(df["decimalLatitude"] != 0) & (df["decimalLongitude"] != 0)]
print("Clean records:", len(df))

df.to_csv("records_clean.csv", index=False)

# Step 5: plot
plt.figure(figsize=(8, 6))
plt.scatter(df["decimalLongitude"], df["decimalLatitude"], s=6, alpha=0.5)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title(f"{SPECIES} records in {COUNTRY}")
plt.savefig("first_map.png", dpi=150)
plt.show()