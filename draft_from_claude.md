# ByteBites — UML Class Diagram (Draft)

Based on `bytebites_spec.md` and the following decisions:

- **Price** lives in `FoodItem` (spec: track price for every item).
- **FoodInventory** is a collection manager (holds all items, filters by category).
- **PurchaseLog** is a multi-item transaction that computes total cost.
- Classes reference each other **by object reference** (not raw identifiers).
- `quantityAvailable` placed on `FoodItem` so stock travels with the item.

## ASCII Class Diagram

```
┌─────────────────────────────────────┐
│             FoodItem                 │
├─────────────────────────────────────┤
│ - itemId: int                        │
│ - name: String                       │
│ - category: String                   │
│ - popularityRating: double           │
│ - price: double                      │
│ - quantityAvailable: int             │
├─────────────────────────────────────┤
│ + getItemId(): int                   │
│ + getName(): String                  │
│ + getCategory(): String              │
│ + getPopularityRating(): double      │
│ + getPrice(): double                 │
│ + getQuantityAvailable(): int        │
└─────────────────────────────────────┘
                  ▲
                  │ 0..*  (holds / manages)
                  │
┌─────────────────────────────────────┐
│           FoodInventory              │
├─────────────────────────────────────┤
│ - items: List<FoodItem>              │
├─────────────────────────────────────┤
│ + addItem(item: FoodItem): void      │
│ + removeItem(item: FoodItem): void   │
│ + filterByCategory(cat: String):     │
│       List<FoodItem>                 │
│ + getAllItems(): List<FoodItem>      │
└─────────────────────────────────────┘


┌─────────────────────────────────────┐
│              Customer                │
├─────────────────────────────────────┤
│ - firstName: String                  │
│ - lastName: String                   │
│ - email: String                      │
├─────────────────────────────────────┤
│ + getFirstName(): String             │
│ + getLastName(): String              │
│ + getEmail(): String                 │
└─────────────────────────────────────┘


┌─────────────────────────────────────┐
│            PurchaseLog               │
├─────────────────────────────────────┤
│ - purchaseDate: Date                 │
│ - customer: Customer                 │
│ - items: List<FoodItem>              │
├─────────────────────────────────────┤
│ + getPurchaseDate(): Date            │
│ + getCustomer(): Customer            │
│ + getItems(): List<FoodItem>         │
│ + computeTotal(): double             │
└─────────────────────────────────────┘
```

## Relationships

```
FoodInventory  ◇──────► FoodItem      1 inventory aggregates 0..* items
PurchaseLog    ────────► Customer      1 log references 1 customer
PurchaseLog    ◇──────► FoodItem       1 log references 1..* items (the cart)
```

## Notes

- `computeTotal()` on `PurchaseLog` sums `price` across its `items`; this is why
  `price` must live on `FoodItem`.
- Customer email is reachable via `purchaseLog.getCustomer().getEmail()` rather
  than a denormalized field on `PurchaseLog`.
