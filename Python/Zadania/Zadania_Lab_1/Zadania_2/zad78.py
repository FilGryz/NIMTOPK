import argparse
from dataclasses import dataclass

import requests


@dataclass
class Brewery:
    id: str
    name: str
    brewery_type: str
    address_1: str | None
    address_2: str | None
    address_3: str | None
    city: str
    state_province: str | None
    postal_code: str | None
    country: str
    longitude: float | str | None
    latitude: float | str | None
    phone: str | None
    website_url: str | None
    state: str | None
    street: str | None

    def __str__(self) -> str:
        return str(vars(self))


parser = argparse.ArgumentParser()
parser.add_argument("--city")
args = parser.parse_args()

response = requests.get(
    "https://api.openbrewerydb.org/v1/breweries",
    params={"per_page": 20, "by_city": args.city},
    timeout=10,
)
response.raise_for_status()

browary = [
    Brewery(**{pole: dane.get(pole) for pole in Brewery.__annotations__})
    for dane in response.json()
]

for browar in browary:
    print(browar)