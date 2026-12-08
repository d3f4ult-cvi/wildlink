import requests
import pandas as pd
import time

URL='https://api.gbif.org/v1/occurrence/search'



def fetch_top_species(class_key,n):

    params={

        'country':'UZ',
        
        'hasCoordinate':'true',

        "hasGeospatialIssue": "false",

        'classKey':class_key,

        'limit':0,

        'facet':'speciesKey',

        'facetLimit':n
    }

    response=requests.get(URL,params=params,timeout=30)

    response.raise_for_status()

    data=response.json()

    counts=data['facets'][0]['counts']

    return [(int(x['name']), x['count']) for x in counts]


def fetch_species_info(species_key):
    url=f"https://api.gbif.org/v1/species/{species_key}"

    response=requests.get(url,timeout=30)

    response.raise_for_status()

    data=response.json()

    return {
        "species_key":species_key,
        "scientific_name":data.get('canonicalName'),
        "common_name":data.get("vernacularName"),
    }



def building_table(class_key,n):
    rows=[]

    for key, count in fetch_top_species(class_key,n):
        info = fetch_species_info(key)

        info['count_uz']=count

        rows.append(info)

        time.sleep(0.2)

    return pd.DataFrame(rows)







if __name__=="__main__":
    
    table = building_table(212, 50)
    print(table.head(10))
    print(table["common_name"].isna().sum())
    table.to_csv("top50_birds.csv", index=False)


