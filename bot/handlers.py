import asyncio
import logging
import uuid
from dataclasses import dataclass
from typing import Optional

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from .data import CITIES, CATALOG_BY_CITY, METRO_BY_CITY, DELIVERY_TYPES
from .keyboards import (
    build_cities_keyboard,
    build_products_keyboard,
    build_metro_keyboard,
    build_delivery_keyboard,
    build_confirm_keyboard,
    build_payment_methods_keyboard,
)


logger = logging.getLogger(__name__)
router = Router()


@dataclass
class OrderData:
    city: Optional[str] = None
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    price_rub: Optional[int] = None
    metro: Optional[str] = None
    delivery_type: Optional[str] = None
    purchase_id: Optional[str] = None


class OrderStates(StatesGroup):
    choosing_city = State()
    choosing_product = State()
    choosing_metro = State()
    choosing_delivery = State()
    confirming_order = State()
    choosing_payment_method = State()


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await state.update_data(order=OrderData().__dict__)
    await message.answer(
        "Welcome! Please choose your city:",
        reply_markup=build_cities_keyboard(CITIES),
    )
    await state.set_state(OrderStates.choosing_city)


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "This is a demo shop bot. Flow: choose city → product → metro → delivery → confirmation → payment.\n"
        "Commands:\n/start — start a new order\n/stop — cancel current order\n/help — show this help\n/photo — demo photo sending\n/echo <text> — bot replies with your text"
    )


@router.message(Command("stop"))
async def cmd_stop(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Your session has been cleared. Send /start to begin again.")


@router.message(Command("echo"))
async def cmd_echo(message: Message):
    text = message.text or ""
    parts = text.split(maxsplit=1)
    payload = parts[1] if len(parts) > 1 else ""
    if not payload:
        await message.answer("Usage: /echo <text>")
        return
    await message.answer(payload)


@router.message(Command("photo"))
async def cmd_photo(message: Message):
    # Demo sending photo by URL. Telegram fetches it directly.
    url = "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/React-icon.svg/512px-React-icon.svg.png"
    await message.answer_photo(photo=url, caption="Demo photo sent by the bot")


@router.callback_query(F.data.startswith("city:"))
async def on_city(callback: CallbackQuery, state: FSMContext):
    city = callback.data.split(":", 1)[1]
    if city not in CITIES:
        await callback.answer("Unknown city", show_alert=True)
        return
    data = await state.get_data()
    order = OrderData(**(data.get("order") or {}))
    order.city = city
    # Build product labels with prices
    products = CATALOG_BY_CITY.get(city, [])
    product_pairs = [(p.id, f"{p.name} — {p.price_rub}₽") for p in products]
    await callback.message.edit_text(
        f"City: {city}\nChoose a product:",
        reply_markup=build_products_keyboard(product_pairs),
    )
    await state.update_data(order=order.__dict__)
    await state.set_state(OrderStates.choosing_product)


@router.callback_query(F.data.startswith("product:"))
async def on_product(callback: CallbackQuery, state: FSMContext):
    product_id = callback.data.split(":", 1)[1]
    data = await state.get_data()
    order = OrderData(**(data.get("order") or {}))
    if order.city is None:
        await callback.answer("Please choose a city first", show_alert=True)
        return
    product = next((p for p in CATALOG_BY_CITY[order.city] if p.id == product_id), None)
    if product is None:
        await callback.answer("Unknown product", show_alert=True)
        return
    order.product_id = product.id
    order.product_name = product.name
    order.price_rub = product.price_rub

    stations = METRO_BY_CITY.get(order.city, [])
    await callback.message.edit_text(
        f"City: {order.city}\nProduct: {order.product_name} — {order.price_rub}₽\n\nChoose a metro station:",
        reply_markup=build_metro_keyboard(stations),
    )
    await state.update_data(order=order.__dict__)
    await state.set_state(OrderStates.choosing_metro)


@router.callback_query(F.data.startswith("metro:"))
async def on_metro(callback: CallbackQuery, state: FSMContext):
    station = callback.data.split(":", 1)[1]
    data = await state.get_data()
    order = OrderData(**(data.get("order") or {}))
    if order.city is None or order.product_id is None:
        await callback.answer("Please start again with /start", show_alert=True)
        return
    stations = set(METRO_BY_CITY.get(order.city, []))
    if station not in stations:
        await callback.answer("Unknown metro station", show_alert=True)
        return
    order.metro = station

    await callback.message.edit_text(
        f"City: {order.city}\nProduct: {order.product_name} — {order.price_rub}₽\nMetro: {order.metro}\n\nChoose delivery type:",
        reply_markup=build_delivery_keyboard(DELIVERY_TYPES),
    )
    await state.update_data(order=order.__dict__)
    await state.set_state(OrderStates.choosing_delivery)


@router.callback_query(F.data.startswith("delivery:"))
async def on_delivery(callback: CallbackQuery, state: FSMContext):
    delivery_type = callback.data.split(":", 1)[1]
    if delivery_type not in DELIVERY_TYPES:
        await callback.answer("Unknown delivery type", show_alert=True)
        return
    data = await state.get_data()
    order = OrderData(**(data.get("order") or {}))
    order.delivery_type = delivery_type
    order.purchase_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"

    text = (
        f"Purchase ID: {order.purchase_id}\n"
        f"Amount to pay: {order.price_rub}₽\n"
        f"Location: {order.city}, metro {order.metro}\n\n"
        "Please proceed to payment by clicking the PAY button. Please note: once the payment process starts, you will have 30 minutes to complete it."
    )
    await callback.message.edit_text(
        text,
        reply_markup=build_confirm_keyboard(),
    )
    await state.update_data(order=order.__dict__)
    await state.set_state(OrderStates.confirming_order)


@router.callback_query(F.data == "action:cancel")
async def on_cancel(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    order = OrderData(**(data.get("order") or {}))
    city = order.city or "Moscow"
    products = CATALOG_BY_CITY.get(city, [])
    product_pairs = [(p.id, f"{p.name} — {p.price_rub}₽") for p in products]
    await callback.message.edit_text(
        f"City: {city}\nChoose a product:",
        reply_markup=build_products_keyboard(product_pairs),
    )
    await state.set_state(OrderStates.choosing_product)


@router.callback_query(F.data == "action:pay")
async def on_pay(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        "Your balance is 0 rub. For payment, choose a method:",
        reply_markup=build_payment_methods_keyboard(),
    )
    await state.set_state(OrderStates.choosing_payment_method)


@router.callback_query(F.data.startswith("paymethod:"))
async def on_payment_method(callback: CallbackQuery, state: FSMContext):
    method = callback.data.split(":", 1)[1]
    if method not in {"card", "btc", "ltc", "xmr"}:
        await callback.answer("Unknown method", show_alert=True)
        return
    await callback.message.edit_text(
        "The provided details are valid for 60 minutes. You will lose your money if you pay later. Transfer the exact amount.")
    await state.clear()
    try:
        await callback.answer()
    except Exception:
        pass