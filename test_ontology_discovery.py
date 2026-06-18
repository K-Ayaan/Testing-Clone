from ontology.ontology_discovery import (
    OntologyDiscovery
)

discovery = (
    OntologyDiscovery()
)

results = (
    discovery.discover(
        "data/unknown_reviews.csv"
    )
)

for word, count in results[:50]:

    print(
        word,
        count
    )