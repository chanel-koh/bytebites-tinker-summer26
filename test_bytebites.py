import pytest
from models import FoodItem, FoodInventory, Customer, PurchaseLog


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def inventory_with_items():
    inv = FoodInventory()
    inv.add_item(FoodItem(1, "Cheeseburger",   "Burgers",  10.00, 20))
    inv.add_item(FoodItem(2, "Veggie Wrap",     "Wraps",     8.50, 15))
    inv.add_item(FoodItem(3, "Cola",            "Drinks",    2.00, 50))
    inv.add_item(FoodItem(4, "Chocolate Cake",  "Desserts",  5.50, 10))
    inv.add_item(FoodItem(5, "Caesar Salad",    "Salads",    7.00, 12))
    return inv


@pytest.fixture
def customer():
    return Customer("Ada", "Lovelace", "ada@example.com")


@pytest.fixture
def burger():
    return FoodItem(10, "Burger", "Burgers", 10.00, 5)


@pytest.fixture
def soda():
    return FoodItem(11, "Soda", "Drinks", 5.00, 5)


# ---------------------------------------------------------------------------
# FoodInventory — declare items, filter, add, remove, get all
# ---------------------------------------------------------------------------

class TestFoodInventory:
    def test_inventory_has_five_items(self, inventory_with_items):
        assert len(inventory_with_items.get_all_items()) == 5

    def test_items_span_different_categories(self, inventory_with_items):
        categories = {item.get_category() for item in inventory_with_items.get_all_items()}
        assert len(categories) == 5

    def test_filter_by_category_returns_matching_items(self, inventory_with_items):
        drinks = inventory_with_items.filter_by_category("Drinks")
        assert len(drinks) == 1
        assert drinks[0].get_name() == "Cola"

    def test_filter_by_category_returns_empty_for_unknown(self, inventory_with_items):
        assert inventory_with_items.filter_by_category("Sushi") == []

    def test_add_item_increases_count(self, inventory_with_items):
        new_item = FoodItem(6, "Lemonade", "Drinks", 3.00, 30)
        inventory_with_items.add_item(new_item)
        assert len(inventory_with_items.get_all_items()) == 6

    def test_added_item_appears_in_filter(self, inventory_with_items):
        new_item = FoodItem(6, "Lemonade", "Drinks", 3.00, 30)
        inventory_with_items.add_item(new_item)
        drinks = inventory_with_items.filter_by_category("Drinks")
        assert len(drinks) == 2

    def test_remove_item_decreases_count(self, inventory_with_items):
        item = inventory_with_items.get_all_items()[0]
        inventory_with_items.remove_item(item)
        assert len(inventory_with_items.get_all_items()) == 4

    def test_removed_item_not_in_inventory(self, inventory_with_items):
        item = inventory_with_items.filter_by_category("Desserts")[0]
        inventory_with_items.remove_item(item)
        assert item not in inventory_with_items.get_all_items()

    def test_get_all_items_returns_all_five(self, inventory_with_items):
        all_items = inventory_with_items.get_all_items()
        names = {item.get_name() for item in all_items}
        assert names == {"Cheeseburger", "Veggie Wrap", "Cola", "Chocolate Cake", "Caesar Salad"}


# ---------------------------------------------------------------------------
# FoodItem — price check
# ---------------------------------------------------------------------------

class TestFoodItem:
    def test_get_price_returns_correct_value(self, burger):
        assert burger.get_price() == 10.00

    def test_get_category_returns_correct_value(self, burger):
        assert burger.get_category() == "Burgers"


# ---------------------------------------------------------------------------
# Customer — purchase history
# ---------------------------------------------------------------------------

class TestCustomer:
    def test_purchase_history_starts_empty(self, customer):
        assert customer.get_purchase_history() == []

    def test_purchase_history_records_log(self, customer, burger, soda):
        log = PurchaseLog(customer, [burger, soda])
        customer._purchase_history.append(log)
        history = customer.get_purchase_history()
        assert len(history) == 1
        assert history[0] is log

    def test_purchase_history_accumulates_multiple_logs(self, customer, burger, soda):
        log1 = PurchaseLog(customer, [burger])
        log2 = PurchaseLog(customer, [soda])
        customer._purchase_history.extend([log1, log2])
        assert len(customer.get_purchase_history()) == 2


# ---------------------------------------------------------------------------
# PurchaseLog — total computation
# ---------------------------------------------------------------------------

class TestPurchaseLog:
    def test_total_burger_and_soda(self, customer, burger, soda):
        log = PurchaseLog(customer, [burger, soda])
        assert log.compute_total() == pytest.approx(15.00)

    def test_total_single_item(self, customer, burger):
        log = PurchaseLog(customer, [burger])
        assert log.compute_total() == pytest.approx(10.00)


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases:
    def test_empty_transaction_total_is_zero(self, customer):
        log = PurchaseLog(customer, [])
        assert log.compute_total() == 0.00

    def test_empty_transaction_does_not_raise(self, customer):
        log = PurchaseLog(customer, [])
        assert log.get_items() == []

    def test_filter_on_empty_inventory_returns_empty(self):
        inv = FoodInventory()
        assert inv.filter_by_category("Burgers") == []

    def test_get_all_items_on_empty_inventory_returns_empty(self):
        inv = FoodInventory()
        assert inv.get_all_items() == []
