---
title: kitchen.inventory API
---

# API: `kitchen.inventory`

## `InventoryManager()`

Агуулахын нөөцийг удирдах гол класс.

Түүхий эдийн нэрийг харьцуулахдаа том/жижиг үсэг болон **нэрийн эхэн ба төгсгөлийн зайг** үл тооно. Нэрийн дундах зай тооцогдоно: `"Гурил  тос"` (2 зай) ба `"Гурил тос"` нь өөр түүхий эд болно.

| Метод | Буцаах утга | Тайлбар | Алдаа |
|---|---|---|---|
| `add_item(name, quantity, unit, min_level=0.0)` | `InventoryItem` | Шинэ түүхий эд бүртгэнэ. Нэр бүртгэлтэй бол зөвхөн нөөцийг нэмнэ (`unit`, `min_level` өөрчлөгдөхгүй). | `quantity <= 0` бол `ValueError` |
| `get_item(name)` | `InventoryItem` | Түүхий эдийн бүртгэлийг нэрээр нь авна. | Бүртгэлгүй нэр бол `UnknownItemError` |
| `consume(name, amount)` | `float` | Нөөцөөс зарцуулж, үлдэгдлийг буцаана. Үлдэгдэлтэй яг тэнцүү хэмжээг зарцуулж болно (үлдэгдэл 0). | `amount <= 0` бол `ValueError`; бүртгэлгүй нэр бол `UnknownItemError`; үлдэгдэл `amount`-аас бага бол `OutOfStockError` |
| `low_stock()` | `list[InventoryItem]` | `quantity <= min_level` болсон түүхий эдүүдийг нэрээр нь эрэмбэлж буцаана. | — |

## `InventoryItem`

Нэг түүхий эдийн бүртгэл (dataclass): `name`, `quantity`, `unit`, `min_level` (анхдагч `0.0`).

## Алдааны класс

- `UnknownItemError` (`KeyError`-ийн дэд класс): бүртгэлгүй түүхий эд нэрлэсэн үед.
- `OutOfStockError` (`ValueError`-ийн дэд класс): нөөц хүрэлцэхгүй байхад зарцуулахыг оролдсон үед.

## Жишээ

```python
from kitchen.inventory import InventoryManager

inv = InventoryManager()
inv.add_item("Гурил", 10, "kg", min_level=2)
inv.consume("Гурил", 3.5)          # 6.5
inv.get_item("  гурил ").unit      # 'kg'
```

## Одоогоор дэмжигдээгүй

- Кирилл/латин нэрийг ижил гэж тооцохгүй: `"Guril"` ба `"Гурил"` нь өөр түүхий эд ([техникийн өр](../requirements/technical-debt.md), TODO #12).

!!! note "AI ашигласан"
    Энэ хуудасны ноорогийг Claude Opus 5.5 (2026-11-23) бичсэн. 5 мэдэгдлийг кодтой тулгаж, 1 алдааг зассан. [AI лог](../project/ai-log.md)-ийн AI-02 бичлэгийг харна уу.
