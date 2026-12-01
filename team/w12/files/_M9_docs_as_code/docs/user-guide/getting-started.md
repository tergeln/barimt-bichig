---
title: Эхлэх
---

# Эхлэх

## Шаардлага

- Python 3.11 эсвэл түүнээс шинэ (CI нь 3.11, 3.12 ашиглана).

## Ашиглах

Репозиторийн үндсэн хавтаснаас:

```python
from kitchen import InventoryManager, OutOfStockError

inv = InventoryManager()
inv.add_item("Өндөг", 30, "ширхэг", min_level=10)
inv.consume("Өндөг", 25)           # 5
[i.name for i in inv.low_stock()]  # ['Өндөг']

try:
    inv.consume("Өндөг", 10)
except OutOfStockError as e:
    print(e)                       # Өндөг: үлдэгдэл 5 ширхэг
```

Бүх методын дэлгэрэнгүйг [API](../api/inventory.md) хуудаснаас харна уу.

## Тест ажиллуулах

```bash
pip install pytest
python -m doctest kitchen/inventory.py
python -m pytest tests -v
```

Баримт бичгийг өөрийн компьютер дээр харах, засахыг [хувь нэмэр оруулах](contributing.md) хуудаснаас харна уу.
