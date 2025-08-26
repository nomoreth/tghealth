from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class Product:
    id: str
    name: str
    price_rub: int


CITIES: List[str] = [
    "Moscow",
    "St. Petersburg",
]

# Catalog per city (could diverge later). For now, same items are available.
CATALOG_BY_CITY: Dict[str, List[Product]] = {
    "Moscow": [
        Product(id="cry05", name="cry0.5", price_rub=1500),
        Product(id="cry1", name="cry1", price_rub=2500),
        Product(id="cry1b", name="cry1 ", price_rub=2500),
        Product(id="yellowcry1", name="yellowcry1", price_rub=2600),
        Product(id="bluecry1", name="bluecry1", price_rub=2600),
        Product(id="redcry1", name="redcry1", price_rub=2600),
        Product(id="me05", name="me 0.5", price_rub=1200),
        Product(id="me1", name="me 1", price_rub=2000),
        Product(id="me2", name="me 2", price_rub=3500),
    ],
    "St. Petersburg": [
        Product(id="cry05", name="cry0.5", price_rub=1500),
        Product(id="cry1", name="cry1", price_rub=2500),
        Product(id="cry1b", name="cry1 ", price_rub=2500),
        Product(id="yellowcry1", name="yellowcry1", price_rub=2600),
        Product(id="bluecry1", name="bluecry1", price_rub=2600),
        Product(id="redcry1", name="redcry1", price_rub=2600),
        Product(id="me05", name="me 0.5", price_rub=1200),
        Product(id="me1", name="me 1", price_rub=2000),
        Product(id="me2", name="me 2", price_rub=3500),
    ],
}

MOSCOW_METROS: List[str] = [
    "Arbatskaya",
    "Tverskaya",
    "Kitay-Gorod",
    "Belorusskaya",
    "Kurskaya",
    "Kievskaya",
    "Paveletskaya",
    "Prospekt Mira",
]

SPB_METROS: List[str] = [
    "Nevsky Prospekt",
    "Ploshchad Vosstaniya",
    "Gostiny Dvor",
    "Tekhnologichesky Institut",
    "Vasileostrovskaya",
    "Lenin Square",
]

METRO_BY_CITY: Dict[str, List[str]] = {
    "Moscow": MOSCOW_METROS,
    "St. Petersburg": SPB_METROS,
}

DELIVERY_TYPES: List[str] = [
    "type1",
    "type2",
    "type3",
]