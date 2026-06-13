# ByteBites — UML Class Diagram (Draft)

Based on `bytebites_spec.md` and the following decisions:

- **Price** lives in `FoodItem` (spec: track price for every item).
- **FoodInventory** is a collection manager (holds all items, filters by category).
- **PurchaseLog** is a multi-item transaction that computes total cost.
- Classes reference each other **by object reference** (not raw identifiers).
- `quantityAvailable` placed on `FoodItem` so stock travels with the item.
- **`PurchaseLog` records which `Customer` placed it** — bidirectional association between `Customer` and `PurchaseLog`.
- **`popularityRating` is a derived attribute** (computed from purchases, not stored directly).

## ASCII Class Diagram

```
┌─────────────────────────────────────┐
│             FoodItem                 │
├─────────────────────────────────────┤
│ - itemId: int                        │
│ - name: String                       │
│ - category: String                   │
│ - /popularityRating: double          │
│ - price: double                      │
│ - quantityAvailable: int             │
├─────────────────────────────────────┤
│ + getItemId(): int                   │
│ + getName(): String                  │
│ + getCategory(): String              │
│ + computePopularityRating(): double  │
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
│ - purchaseHistory: List<PurchaseLog> │
├─────────────────────────────────────┤
│ + getFirstName(): String             │
│ + getLastName(): String              │
│ + getEmail(): String                 │
│ + getPurchaseHistory():              │
│       List<PurchaseLog>              │
│ + verifyUser(): Boolean              │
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
Customer       ◇──────► PurchaseLog   1 customer aggregates 0..* logs (purchaseHistory)
PurchaseLog    ────────► Customer      1 log references back to 1 customer (placedBy) — bidirectional
PurchaseLog    ◇──────► FoodItem      1 log aggregates 1..* items (the cart)
```

## Notes

- `computeTotal()` on `PurchaseLog` sums `price` across its `items`; this is why
  `price` must live on `FoodItem`.
- Customer email is reachable via `purchaseLog.getCustomer().getEmail()` rather
  than a denormalized field on `PurchaseLog`.
- `Customer` and `PurchaseLog` are bidirectionally associated: `Customer` holds
  `purchaseHistory: List<PurchaseLog>`, and `PurchaseLog` holds `customer: Customer`.
- `popularityRating` is a derived attribute (`/` prefix) on `FoodItem` — computed
  from purchase data via `computePopularityRating()`, not stored directly.
