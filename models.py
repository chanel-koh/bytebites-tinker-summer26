# ByteBites data models
#
# FoodItem       - a single menu item with name, price, category, and a derived popularity rating
# FoodInventory  - holds all FoodItems; supports filtering by category
# Customer       - a verified user with a name and a history of PurchaseLogs
# PurchaseLog    - one transaction: references the Customer who placed it, holds 1..* FoodItems, computes total cost
