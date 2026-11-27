"""OpenTable scraper API: DataGuru Python SDK example.

Runs DataGuru's OpenTable APIs and prints the JSON they return:
  - OpenTable Restaurant Details: $0.02 per successful request ($20.00 per 1,000)
  - OpenTable Restaurant Search: $0.02 per successful request ($20.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py opentable-restaurant-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def opentable_restaurant_details(dg):
    """OpenTable Restaurant Details: Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs."""
    return dg.call(
        "opentable-restaurant-details",
        restaurant_url="https://www.opentable.com/r/the-original-ivy-west-end-london",
    )


def opentable_restaurant_search(dg):
    """OpenTable Restaurant Search: Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options."""
    return dg.call(
        "opentable-restaurant-search",
        query="italian new york",
    )


EXAMPLES = {
    "opentable-restaurant-details": opentable_restaurant_details,
    "opentable-restaurant-search": opentable_restaurant_search,
}
DEFAULT = ['opentable-restaurant-details', 'opentable-restaurant-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
