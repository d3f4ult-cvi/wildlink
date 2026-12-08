# WILDLINK notes

## 6 Dec 2026, how it started

I was sitting in the kitchen looking at the plants and a bird (no idea which one) landed on top of one and flew away. And then ONE IDEA popped into my head.

The question I want to answer:

"In Uzbekistan, which parcels of land, if restored, would most improve connectivity for species, and would that advice have been correct in the past?"

There's a problem with it already: one piece of land can't help every species. A gazelle and a golden eagle need totally different places. So later I'll have to pick one habitat and 1-3 species. Not yet, first I need to see what data even exists.

I live in Tashkent and sometimes in Namangan. WWF says Uzbekistan has more than 15,000 recorded species. Big number, isn't it?
https://www.wwfcentralasia.org/en/what_we_do/uzbekistan/

My first rough sorting of species by where they live:
- deserts: gazelles, sand cats, desert monitors, saxaul trees
- mountains: snow leopards, Tian Shan brown bears, golden eagles, juniper trees
- river valleys: Bukhara deer, wild boar, pheasants, poplars
- wetlands and lakes: catfish, carp, pelicans, cranes

## What GBIF is

GBIF (Global Biodiversity Information Facility) collects animal and plant sightings from lots of places and puts them in one free database. I can use it through the website, an API, or downloads.

```
iNaturalist      ─┐
eBird      ───────┤
Museums      ─────┼──→  GBIF  ──→  me (website, API, downloads)
Universities      ┤
Research projects ┘
```

The quality isn't equal everywhere, because some records come from museum scientists and some from people with a phone. I have to cite GBIF in the README.

## Experiment 1: how many records does GBIF have for Uzbekistan? (6 Dec)

Before looking, I guessed 200,000 animal records. Just intuition.

Then I checked, adding one filter at a time:

1. country=UZ only: 269,524
2. plus hasCoordinate=true: 209,273 (lost 60,251, about 22%)
3. plus hasGeospatialIssue=false: 207,062 (lost another 2,211, about 1%)
4. plus kingdomKey=1, animals only: 131,858

I first thought 269,524 was "pretty close" to my guess, but that was wrong. The first three numbers count everything alive, including plants and fungi, and my guess was about animals. The fair comparison is the last one: I guessed 200,000, the real number is 131,858, so I was about 50% too high. Right size of number, still too high.

Why the filters: a map needs coordinates, so records without them are useless to me. The geospatial filter removes records GBIF itself marked as suspicious.

Why would a record have no coordinates? My guess is old museum specimens that only say a place name. I haven't tested that.

## Experiment 2: what kind of animals?

Same filters as above (coordinates, no issues):

- birds (classKey=212): 97,601, which is 74% of the animals
- mammals (classKey=359): 883, less than 1%
- everything else (insects, fish, reptiles...): 33,374, worked out by subtraction

Birds have about 110 times more records than mammals. So mammals are probably too thin to model, and my species will most likely be a bird. I think it's because people love photographing birds (eBird, iNaturalist), which means the data shows where people look, not only where animals are. Need to remember that.

Still open: a GBIF report from 2025 said 1,879 mammal records, and I get 883. Maybe my filters explain it. I can test by removing them.

## 8 Dec, Experiment 3: which birds show up most?

Top 5 bird species in Uzbekistan by number of records:

1. Common myna (Acridotheres tristis): 4,452
2. Eurasian magpie (Pica pica): 2,986
3. Rock pigeon (Columba livia): 2,563
4. Crested lark (Galerida cristata): 2,296
5. barn swallow (Hirundo rustica)?: 2,128

Together that's about 14.8% of all bird records.

The question mark on number 5 is real. My first screenshot said 2,128, but the newer JSON has a different species key (9515886) in 5th place with 2,134. I haven't looked that key up yet, so I can't say it's the barn swallow. Could be a data update, could be a different bird.

The top 50 species together hold 54,478 of the 97,601 bird records, about 56%. So half of all bird data comes from just 50 species.

My guess is that most of them live around people or farms. That makes sense, since that's where people are. But I should check each bird properly instead of assuming. The myna and the pigeon are clearly town birds, the others I'm not sure about.

## Experiment 4: the code

File: `Top50_birds_classification.py`. So far I have three functions:

- `fetch_top_species(class_key, n)` asks GBIF for the n species with the most records
- `fetch_species_info(species_key)` gets the scientific and common name of one species
- `building_table(class_key, n)` puts them together into a table

The small tests work (50 species, total 54,478, names look right). But I haven't made the full 50-bird table yet, because my last run got stuck waiting for the connection and I stopped it. The sorting of birds into city birds and wild birds isn't done either.

Mistakes I made on the way, so I don't repeat them:
- I typed the wrong field names inside `.get()` and got `None` everywhere, with no error at all. `.get()` doesn't complain, so I have to print and look.
- I had the same key twice in a dictionary and Python quietly kept only one.
- I had a typo in a filter name (`hashasGeospatialIssue`) and didn't notice, because the URL already had that filter in it. My test passed for the wrong reason.
- Functions have to be written above the `if __name__ == "__main__":` part.

## Things I still don't know

- Which bird is key 9515886?
- Why did the house sparrow have 1,274 records on GBIF but 1,220 after my cleaning?
- Why 883 mammals for me and 1,879 in the report?
- Are the records without coordinates mostly museum specimens?
- Are there enough records (maybe 50-200) for a bird that actually needs wild habitat?

## What's next

1. Run the table build again with `requests.Session()` and `try/except`, so one failed request doesn't kill everything.
2. Decide my own rules for "urban bird", "farmland bird", "specialist".
3. Label the top 50 by hand and write down a source for each.
4. Look further down the list than rank 50 for specialist birds.

## Things I keep telling myself

- Check that a number really measures what I call it (all life is not wildlife).
- Guess first, measure second, and don't change the guess afterwards.
- Write down where a fact came from, or mark it "not verified".
- GBIF changes every day, so write the date next to every number.
- If a test passes even when the code is broken, it isn't testing anything.

## Queries I used

All start with `https://api.gbif.org/v1/occurrence/search` and end with `limit=0`:

- `?country=UZ`
- `?country=UZ&hasCoordinate=true`
- `?country=UZ&hasCoordinate=true&hasGeospatialIssue=false`
- the same plus `&kingdomKey=1` (animals)
- the same plus `&classKey=212` (birds)
- the same plus `&classKey=359` (mammals)
- birds plus `&facet=speciesKey&facetLimit=50` (top 50)