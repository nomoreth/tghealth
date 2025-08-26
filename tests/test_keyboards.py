import pytest

from bot.keyboards import (
	build_cities_keyboard,
	build_products_keyboard,
	build_metro_keyboard,
	build_delivery_keyboard,
	build_confirm_keyboard,
	build_payment_methods_keyboard,
)


def test_build_cities_keyboard():
	kb = build_cities_keyboard(["Moscow", "St. Petersburg"])  # type: ignore
	assert kb.inline_keyboard
	assert len(kb.inline_keyboard[0]) == 2
	assert kb.inline_keyboard[0][0].text == "Moscow"


def test_build_products_keyboard():
	kb = build_products_keyboard([("p1", "Product 1"), ("p2", "Product 2")])  # type: ignore
	assert len(kb.inline_keyboard) >= 1
	assert kb.inline_keyboard[0][0].callback_data.startswith("product:")


def test_build_metro_keyboard():
	kb = build_metro_keyboard(["Arbatskaya", "Tverskaya"])  # type: ignore
	assert kb.inline_keyboard


def test_build_delivery_keyboard():
	kb = build_delivery_keyboard(["type1", "type2", "type3"])  # type: ignore
	assert kb.inline_keyboard


def test_build_confirm_keyboard():
	kb = build_confirm_keyboard()
	texts = [btn.text for row in kb.inline_keyboard for btn in row]
	assert "Pay" in texts and "Cancel" in texts


def test_build_payment_methods_keyboard():
	kb = build_payment_methods_keyboard()
	texts = [btn.text for row in kb.inline_keyboard for btn in row]
	for t in ["Payment to card", "Bitcoin", "Litecoin", "Monero"]:
		assert t in texts