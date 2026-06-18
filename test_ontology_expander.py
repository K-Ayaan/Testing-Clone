from intelligence.ontology_expander import (
    OntologyExpander
)

expander = OntologyExpander(
    "data/issues_reviews.csv"
)

terms = expander.discover_terms(
    top_n=50
)

print(terms)