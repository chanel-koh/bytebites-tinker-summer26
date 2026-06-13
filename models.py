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
        """Returns the unique identifier for this food item."""
        return self._item_id

    def get_name(self) -> str:
        """Returns the display name of this food item."""
        return self._name

    def get_category(self) -> str:
        """Returns the category this item belongs to (e.g. 'Drinks', 'Desserts')."""
        return self._category

    def get_price(self) -> float:
        """Returns the price of this item in dollars."""
        return self._price

    def get_quantity_available(self) -> int:
        """Returns how many units of this item are currently in stock."""
        return self._quantity_available

    def compute_popularity_rating(self) -> float:
        """Derives a popularity score from the number of times this item has been purchased."""
        return float(self._purchase_count)


class FoodInventory:
    def __init__(self):
        self._items: list[FoodItem] = []

    def add_item(self, item: FoodItem) -> None:
        """Adds a FoodItem to the inventory."""
        self._items.append(item)

    def remove_item(self, item: FoodItem) -> None:
        """Removes a FoodItem from the inventory."""
        self._items.remove(item)

    def filter_by_category(self, category: str) -> list[FoodItem]:
        """Returns all items whose category matches the given string."""
        return [item for item in self._items if item.get_category() == category]

    def get_all_items(self) -> list[FoodItem]:
        """Returns a copy of all items currently in the inventory."""
        return list(self._items)


class PurchaseLog:
    def __init__(self, customer: Customer, items: list[FoodItem], purchase_date: datetime = None):
        self._customer = customer
        self._items = items
        self._purchase_date = purchase_date or datetime.now()

    def get_purchase_date(self) -> datetime:
        """Returns the date and time this transaction was created."""
        return self._purchase_date

    def get_customer(self) -> Customer:
        """Returns the Customer who placed this order."""
        return self._customer

    def get_items(self) -> list[FoodItem]:
        """Returns a copy of the list of FoodItems in this transaction."""
        return list(self._items)

    def compute_total(self) -> float:
        """Sums the price of every item in this transaction and returns the total cost."""
        return sum(item.get_price() for item in self._items)


class Customer:
    def __init__(self, first_name: str, last_name: str, email: str):
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._purchase_history: list[PurchaseLog] = []

    def get_first_name(self) -> str:
        """Returns the customer's first name."""
        return self._first_name

    def get_last_name(self) -> str:
        """Returns the customer's last name."""
        return self._last_name

    def get_email(self) -> str:
        """Returns the customer's email address."""
        return self._email

    def get_purchase_history(self) -> list[PurchaseLog]:
        """Returns a copy of all PurchaseLogs associated with this customer."""
        return list(self._purchase_history)

    def verify_user(self) -> bool:
        """Returns True if the customer has a non-empty email containing '@', confirming they are a real user."""
        return bool(self._email) and "@" in self._email
