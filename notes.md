# WILDLINK notes

## 6 Dec 2026, how it started

I was sitting in the kitchen looking at the plants and a bird (no idea which one) landed on top of one and flew away. And then ONE IDEA popped into my head.

The question I want to answer:

"In Uzbekistan, which parcels of land, if restored, would most improve connectivity for species, and would that advice have been correct in the past?"

There's a problem with it already: one piece of land can't help every species. A gazelle and a golden eagle need totally different places. So I'll have to pick one habitat and 1-3 species. I'm doing that step by step, starting with the data.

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

Birds have about 110 times more records than mammals. I think that's because people love photographing birds (eBird, iNaturalist), which means the data shows where people look, not only where animals are. I need to remember that.

Still open: a GBIF report from 2025 said 1,879 mammal records, and I get 883. Maybe my filters explain it. I can test by removing them.

## Decision: I'm focusing on birds only

Reason: mammals have too few records to model even one species, and "other animals" is a mix of groups that would each need their own habitat knowledge. Birds have the data.

The code takes the class number as an input, so if birds don't work out I can change one number and try another group.

## Experiment 3: which birds show up most? (8 Dec)

Top 5 bird species in Uzbekistan by number of records:

1. Common myna (Acridotheres tristis): 4,452
2. Eurasian magpie (Pica pica): 2,986
3. Rock pigeon (Columba livia): 2,563
4. Crested lark (Galerida cristata): 2,296
5. Barn swallow (Hirundo rustica): 2,134

Together that's 14,431 records, about 14.8% of all bird records.

**The puzzle is solved, partly.** My first screenshot said rank 5 had 2,128 records, and the later JSON had species key 9515886 with 2,134. I looked up that key and it is the barn swallow. So it's the same bird. What I haven't explained is the difference of 6 records. Most likely GBIF added records between my two queries, but I haven't tested it. Lesson: the same query on a different day can give a different number, so the date goes next to every result.

The top 50 species together hold 54,478 of the 97,601 bird records, about 56%. So half of all bird data comes from just 50 species.

The top 5 are mostly town or farmland birds, which is where people are. So the records mostly show people, not wild habitat. That's the main thing I've learned so far. I still need to check each bird properly with a source instead of trusting my feeling.

## Experiment 4: the code

File: `Top50_birds_classification.py`. I wrote three functions:

- `fetch_top_species(class_key, n)` asks GBIF for the n species with the most records
- `fetch_species_info(species_key)` gets the scientific and common name of one species
- `building_table(class_key, n)` puts them together into a table

The table is built and saved as `top50_birds.csv`. Still to check: that it has 50 rows, that the counts add up to 54,478, and how many species have no common name.

Next in the code: handle network failures (`requests.Session()` and `try/except`), because one of my runs got stuck waiting for the connection.

Mistakes I made on the way, so I don't repeat them:
- I typed the wrong field names inside `.get()` and got `None` everywhere, with no error at all. `.get()` doesn't complain, so I have to print and look.
- I had the same key twice in a dictionary and Python quietly kept only one.
- I had a typo in a filter name (`hashasGeospatialIssue`) and didn't notice, because the URL already had that filter in it. My test passed for the wrong reason.
- Functions have to be written above the `if __name__ == "__main__":` part.

## A second source: the Avibase checklist

I found an Avibase checklist for Uzbekistan: https://avibase.bsc-eoc.org/checklist.jsp?region=UZ&list=howardmoore

Idea: compare it with GBIF. Which birds on the checklist have no records, or very few, in my data? Those are the data-poor birds. Before I can compare, I have to check two things: how many species the list has, and whether its scientific names match GBIF's (different taxonomies can use different names for the same bird).

Careful with species totals: different sources give different numbers for Uzbekistan. OSME says 467 bird species, BirdLife's country profile says 354. Lists count different things (rare visitors, for example). So I always write down which list a number comes from.

## Things I still don't know

- Why 6 more records for the barn swallow on the second query?
- Why did the house sparrow have 1,274 records on GBIF but 1,220 after my cleaning?
- Why 883 mammals for me and 1,879 in the report?
- Are the records without coordinates mostly museum specimens?
- Are there enough records (maybe 50-200) for a bird that actually needs wild habitat?
- Does the Avibase list use the same scientific names as GBIF?

## What's next

1. Check the CSV (rows, total, missing names).
2. Write my own rules for "urban bird", "farmland bird", "specialist", "migratory", before labeling anything.
3. Label the top 50 by hand and write down a source for each.
4. Look further down the list than rank 50 for specialist birds.
5. Compare GBIF species with the Avibase checklist.
6. Make the code handle network failures.
7. Delete `fetch_gbif.py` if I'm no longer using it.

## Talking to real people

I want feedback early, while changing direction is still cheap.

Who:
- Uzbekistan Society for the Protection of Birds (UzSPB), BirdLife's partner in Uzbekistan. Draft email written, **not sent yet**. I need to find their current contact myself from their official site.
- An author of a published Uzbekistan bird guide or paper
- A contact person from a bird dataset page on GBIF
- Later: a university lecturer, WWF Central Asia, the Uzbekistan birdwatching community (uzbekistan.birds.watch)

How:
- Short email (about 150 words): who I am, one real result with a number, one specific question, a link to my GitHub.
- The question: which bird species in Uzbekistan depend on intact natural habitat and have reliable survey data?
- Ask about species and habitat, never for locations of rare birds.
- One follow-up after two weeks, then move on.

Log of emails sent and replies (including criticism):
- (none yet)

What I can honestly claim today: I measured how thin and biased the GBIF bird data for Uzbekistan is. I can't claim any impact until someone actually uses it.

## Things I keep telling myself

- Check that a number really measures what I call it (all life is not wildlife).
- Guess first, measure second, and don't change the guess afterwards.
- Write down where a fact came from, or mark it "not verified".
- GBIF changes every day, so write the date next to every number.
- If a test passes even when the code is broken, it isn't testing anything.
- A small finished project beats a big one I abandon.

## Queries I used

All start with `https://api.gbif.org/v1/occurrence/search` and end with `limit=0`:

- `?country=UZ`
- `?country=UZ&hasCoordinate=true`
- `?country=UZ&hasCoordinate=true&hasGeospatialIssue=false`
- the same plus `&kingdomKey=1` (animals)
- the same plus `&classKey=212` (birds)
- the same plus `&classKey=359` (mammals)
- birds plus `&facet=speciesKey&facetLimit=50` (top 50)