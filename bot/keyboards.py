from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import Iterable


def build_cities_keyboard(cities: Iterable[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for city in cities:
        builder.button(text=city, callback_data=f"city:{city}")
    builder.adjust(2)
    return builder.as_markup()


def build_products_keyboard(products: Iterable[tuple[str, str]]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for product_id, product_label in products:
        builder.button(text=product_label, callback_data=f"product:{product_id}")
    builder.adjust(1)
    return builder.as_markup()


def build_metro_keyboard(stations: Iterable[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for station in stations:
        builder.button(text=station, callback_data=f"metro:{station}")
    builder.adjust(2)
    return builder.as_markup()


def build_delivery_keyboard(options: Iterable[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for option in options:
        builder.button(text=option, callback_data=f"delivery:{option}")
    builder.adjust(3)
    return builder.as_markup()


def build_confirm_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Pay", callback_data="action:pay")
    builder.button(text="Cancel", callback_data="action:cancel")
    builder.adjust(2)
    return builder.as_markup()


def build_payment_methods_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Payment to card", callback_data="paymethod:card")
    builder.button(text="Bitcoin", callback_data="paymethod:btc")
    builder.button(text="Litecoin", callback_data="paymethod:ltc")
    builder.button(text="Monero", callback_data="paymethod:xmr")
    builder.adjust(2)
    return builder.as_markup()