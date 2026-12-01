---
title: Архитектурын тойм
---

# Архитектурын тойм

## Модулийн бүтэц

| Файл | Үүрэг |
|---|---|
| `kitchen/__init__.py` | Нийтийн API-г экспортлоно: `InventoryManager`, `InventoryItem`, `OutOfStockError`, `UnknownItemError` |
| `kitchen/inventory.py` | Агуулахын логик. Өгөгдлийг санах ойд (`dict`) хадгална; өгөгдлийн сан, файл ашиглахгүй |
| `tests/test_ai_hallucinations.py` | AI-ийн docstring дахь ghost API-г илрүүлэх тест |
| `docs/source/` | Sphinx autodoc тохиргоо (docstring лавлах) |

## Классын диаграм

Эх файл: [`class-diagram.mmd`](class-diagram.mmd)

```mermaid
classDiagram
    class InventoryManager {
        -dict~str, InventoryItem~ _items
        +add_item(name, quantity, unit, min_level=0.0) InventoryItem
        +get_item(name) InventoryItem
        +consume(name, amount) float
        +low_stock() list~InventoryItem~
        -_normalize(name)$ str
    }
    class InventoryItem {
        +str name
        +float quantity
        +str unit
        +float min_level = 0.0
    }
    class UnknownItemError
    class OutOfStockError
    KeyError <|-- UnknownItemError
    ValueError <|-- OutOfStockError
    InventoryManager "1" o-- "*" InventoryItem
    InventoryManager ..> UnknownItemError : шиднэ
    InventoryManager ..> OutOfStockError : шиднэ
```

## Шийдвэрүүд

- **Санах ойд хадгалах:** Одоогийн хувилбар нь хадгалалтгүй. Програм дуусахад өгөгдөл устна.
- **Нэр нормчлол:** `strip().casefold()`. Дэлгэрэнгүй: [шаардлага FR-04](../requirements/index.md).

Баримт бичгийн pipeline-ийн бүтцийг [docs-as-code pipeline](docs-pipeline.md) хуудаснаас харна уу.
