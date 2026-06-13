# ByteBites data models
#
# FoodItem       - a single menu item with name, price, category, and a derived popularity rating
# FoodInventory  - holds all FoodItems; supports filtering by category
# Customer       - a verified user with a name and a history of PurchaseLogs
# PurchaseLog    - one transaction: references the Customer who placed it, holds 1..* FoodItems, computes total cost

from __future__ import annotations
from datetime import datetime


class FoodItem:
    def __init__(self, item_id: int, name: str, category: str, price: float, quantity_available: int):
        self._item_id = item_id
        self._name = name
        self._category = category
        self._price = price
        self._quantity_available = quantity_available
        self._purchase_count = 0

    def get_item_id(self) -> int:
        return self._item_id

    def get_name(self) -> str:
        return self._name

    def get_category(self) -> str:
        return self._category

    def get_price(self) -> float:
        return self._price

    def get_quantity_available(self) -> int:
        return self._quantity_available

    def compute_popularity_rating(self) -> float:
        return float(self._purchase_count)


class FoodInventory:
    def __init__(self):
        self._items: list[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        self._items.append(item)

    def remove_item(self, item: FoodItem) -> None:
        self._items.remove(item)

    def filter_by_category(self, category: str) -> list[FoodItem]:
        return [item for item in self._items if item.get_category() == category]

    def get_all_items(self) -> list[FoodItem]:
        return list(self._items)


class PurchaseLog:
    def __init__(self, customer: Customer, items: list[FoodItem], purchase_date: datetime = None):
        self._customer = customer
        self._items = items
        self._purchase_date = purchase_date or datetime.now()

    def get_purchase_date(self) -> datetime:
        return self._purchase_date

    def get_customer(self) -> Customer:
        return self._customer

    def get_items(self) -> list[FoodItem]:
        return list(self._items)

    def compute_total(self) -> float:
        return sum(item.get_price() for item in self._items)


class Customer:
    def __init__(self, first_name: str, last_name: str, email: str):
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._purchase_history: list[PurchaseLog] = []

    def get_first_name(self) -> str:
        return self._first_name

    def get_last_name(self) -> str:
        return self._last_name

    def get_email(self) -> str:
        return self._email

    def get_purchase_history(self) -> list[PurchaseLog]:
        return list(self._purchase_history)

    def verify_user(self) -> bool:
        return bool(self._email) and "@" in self._email
