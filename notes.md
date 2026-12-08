# MY LIFE IS GOOD! 5-th December 2026

While I was sitting in the kitchen staring to the nested plants, one bird (idk the name) landed to the top of the plant and then flied away. Then suddenly, ONE IDEA came to my mind!


# THE IDEA: (the one:)
# "In Uzbekistan, which parcels of land, if restored, would most improve connectivity for species and would that advice have been correct in the past?"


I live in Uzbekistan Tashkent and sometimes Namangan. In my country, based on internet results, there are more than 15 000 recorded species. Big numbers, isn't it?
(source:"https://www.wwfcentralasia.org/en/what_we_do/uzbekistan/")



Now let's Classify these species based on living conditions:

DESERTS: heat-adapted species like gazelles, sand cats, desert monitors and saxaul trees.

MOUNTAINS: cold, high-altitude adapted species such as snow leopards, Tian Shan brown bears, golden eagles and juniper trees.

RIVER VALLEYS: riverside species like Bukhara deer, wild boars, pheasants and moisture-loving poplars.

WETLAND&LAKES: Freshwater species such as catfish, carp, pelicans and cranes. 


---------------------------------------------------------------------------------------------------------

Now Thanks to Claude I found the **GBIF** (Global Biodiversity Information Facility) which provides biodiversity data for free and accessible for anyone!


HERE YOU CAN SEE HOW IT WORKS:

   iNaturalist   ─┐
   eBird   ───────┤
   Museums   ─────┼──→  GBIF  ──→  USER (website, API, downloads)
   Universities   ┤
Research projects ┘


---------------------------------------------------------------------------------------------------------
# "(06.12.2026)"

Before analysing the Dataset from GBIF, I wanted to predict how many WILDLIFE RECORDS does GBIF hold for UZBEKISTAN? 

Well..., I think it is probably 200 000 wildlife records! (Just intuition)


Now Let's Check my Intuition!!!!!!!!!


Based on the filter, there are **269 524** records of all life (plants, fungi, animals) which is pretty close to my prediction!

Also I was interested using different filters like :

1) + HAS COORDINATES = 209 273            ("&hasCoordinate=true"  added)
2) + NO GEOSPATIAL ISSUES = 207 062       ("&hasCoordinate=true&hasGeospatialIssue=false"  added)
3) ONLY ANIMALS = 131 858                 ("&kingdomKey=1"  added)
4) ONLY BIRDS = 97 601                    ("&classKey=212"  added)
5) ONLY MAMMALS = 883                     ("&classKey=359"  added)



# MY RESULTS
**Group**	           **Count**	                     **(%) of 131 858 animals**
Birds               (classKey=212)	                        97 601	(74.0%)
Mammals             (classKey=359)	                        883	    (0.67%)
Other animals       (insects, fish, reptiles, etc.)	        33 374	(25.3%)



("https://api.gbif.org/v1/occurrence/search?country=UZ&limit=0")
("https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&limit=0") #1
("https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&limit=0") #2
("https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&limit=0&kingdomKey=1") #3
("https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&limit=0&classKey=212") #4
("https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&limit=0&classKey=359") #5



---------------------------------------------------------------------------------------------------------
# "(08.12.2026)"
So you can see that **Birds** account for the largest proportion of Animals which is approximately 74%.

If The Birds are most common species that are recorded, then what kind of birds are the most frequent?

More formally: "Among bird records in Uzbekistan, which 5 species have the most records?"

![alt text](TOP5_UZB_BIRDS_GBIF.png)  you can see here!

TOP 1 : Acridotheres tristis (myna) (4452)
TOP 2 : Pica pica (magpie) (2986)
TOP 3 : Columba livia J. F. Gmelin, 1789    (rock dove) (2563)
TOP 4 : Galerida cristata   (crested lark) (2296)
TOP 5 : Hirundo rustica Linnaeus, 1758   (barn swallow) (2134)


What share do these top 5 make up together? ->  ((4452+2986+2563+2296+2128)/97601)*100  ~  14.77%

Additionally, all of these birds live commonly around people, which is logical, isn't it?

(source : "https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&classKey=212&limit=0&facet=speciesKey&facetLimit=5")

(source : "https://www.gbif.org/species/KEY" type key to find the species)


------------------------------------------------------------
Now, Let's push our boundry!

Let's look for TOP 50 Birds:


