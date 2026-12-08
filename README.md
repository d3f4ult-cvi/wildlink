# WILDLINK

**Where in Uzbekistan would restoring habitat best reconnect bird populations, and would that advice have been right in the past?**

WILDLINK is a student research project. It starts from public biodiversity records, works out what they can and can't tell us about wildlife in Uzbekistan, and builds toward a habitat-corridor planner that checks its own advice against past data.

## Status: early stage (data exploration)

- [x] Set up repo and environment
- [x] Measure the GBIF data for Uzbekistan
- [x] Choose a focus group (birds)
- [x] Build a table of the 50 most-recorded bird species
- [ ] Label each species by habitat (urban, farmland, specialist, migratory)
- [ ] Choose 1-3 focal species with enough records
- [ ] Study area and environment layers (land cover, roads, rivers)
- [ ] Habitat model with honest, spatially-split validation
- [ ] Connectivity analysis and restoration recommendations
- [ ] Backtest against past data
- [ ] Public web map and write-up

## First findings (GBIF data, queried 6-8 December 2026)

All counts use records located in Uzbekistan, with coordinates and no GBIF geospatial issues.

- GBIF holds **131,858** animal records that meet these conditions.
- **Birds are 97,601 of them (74%).** Mammals are only **883 (under 1%)**, too few to model a single species.
- The 5 most-recorded birds (common myna, Eurasian magpie, rock pigeon, crested lark, barn swallow) make up about **14.8%** of bird records, and are mostly town or farmland birds.
- The top 50 species hold **54,478** of the 97,601 bird records (about 56%).

**What this suggests:** the records show where people are looking at least as much as where birds live. Any habitat model has to correct for that, or it will learn "birds like towns and roads."

These are first results from one data source on one date. GBIF counts change daily, and I haven't yet verified every species' habitat.

## Method so far

1. Query the [GBIF occurrence API](https://techdocs.gbif.org/en/openapi/v1/occurrence) with filters (country, coordinates present, no geospatial issues).
2. Group bird records by species and take the top N.
3. Look up each species' scientific and common names.
4. Save the result as a table (`top50_birds.csv`).

## Run it yourself

Requires Python 3.11+.

```bash
python -m venv venv
venv\Scripts\activate        # Windows (macOS/Linux: source venv/bin/activate)
pip install requests pandas
python Top50_birds_classification.py
```

This downloads the current top 50 bird species and writes `top50_birds.csv`. Numbers will differ slightly from those above, because GBIF is updated continuously.

## Files

- `top50_birds_classification.py`: fetches the top bird species and builds the table
- `top50_birds.csv`: the resulting table (species key, scientific name, common name, record count)
- `notes.md`: my research log, including mistakes and open questions
- `first_map.png`: early figures

## Data sources

- GBIF.org, occurrence search via the public API, accessed 6-8 December 2026. Please see GBIF's citation guidance for how to cite data in published work.
- Planned: ESA WorldCover, Hansen Global Forest Change, OpenStreetMap, Avibase checklist for Uzbekistan (for comparing recorded species with the known bird list).

## Limits

- Citizen-science records are biased toward cities, roads, and popular species.
- Coordinates of sensitive species will be coarsened before anything is published.
- Recommendations from this project are intended for expert review, not as a replacement for field knowledge.

## Who built what

- Bobur Xoshimjanov: everything so far (idea, data exploration, code, notes)

## Contact and feedback

Corrections and advice are welcome. Please open an issue on this repository.