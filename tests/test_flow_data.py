from bot.data import CITIES, CATALOG_BY_CITY, METRO_BY_CITY, DELIVERY_TYPES


def test_cities_nonempty():
	assert set(CITIES) == {"Moscow", "St. Petersburg"}


def test_catalog_has_prices():
	for city, items in CATALOG_BY_CITY.items():
		assert city in CITIES
		assert items
		for p in items:
			assert p.price_rub > 0
			assert isinstance(p.name, str)


def test_metro_mapping():
	for city, stations in METRO_BY_CITY.items():
		assert city in CITIES
		assert stations


def test_delivery_types():
	assert DELIVERY_TYPES == ["type1", "type2", "type3"]