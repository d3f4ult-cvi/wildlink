import requests

URL='https://api.gbif.org/v1/occurrence/search?country=UZ&hasCoordinate=true&hasGeospatialIssue=false&classKey=212&limit=0&facet=speciesKey&facetLimit=50'



def fetch_top_species(class_key,n):

    params={

        'country':'UZ',
        
        'hasCoordinate':'true',

        "hasCoordinate": "true",

        'classKey':class_key,

        'limit':0,

        'facet':'speciesKey',

        'facetLimit':n
    }

    response=requests.get(URL,params=params,timeout=30)

    response.raise_for_status()

    df=response.json()

    counts=df['facets'][0]['counts']

    return [(int(x['name']), x['count']) for x in counts]

if __name__=="__main__":
    top=fetch_top_species(212,50)

    print(len(top))

    print(top[:3])