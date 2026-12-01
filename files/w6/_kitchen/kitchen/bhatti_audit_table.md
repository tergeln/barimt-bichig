# Bhatti-ийн 5 зарчмаар аудит — `InventoryManager`

> **Анхаар:** `audit/ai_generated.py` нь AI-ийн (Claude) үүсгэсэн жишиг хувилбар. Өөрийн GPT-4/Claude-д ажиллуулсан prompt, түүний хариуг доор нэмж, хүснэгтийг өөрийн үр дүнтэй тулгаарла.

**Prompt:** «Python класс `InventoryManager`-ийн бүх public метод дээр docstring бич.» (кодыг хавсаргаагүй, зөвхөн нэр өгсөн → hallucination-д эмзэг нөхцөл)

## Аудитын матриц

| # | Байршил | Explained (тайлбарласан) | Concise (товч) | Clear (тод) | Usable (хэрэглэхүйц) | Trustworthy (найдвартай) | Дүгнэлт |
|---|---|---|---|---|---|---|---|
| 1 | Класс docstring | ✗ Юуг, яагаад гэдэг байхгүй | ✗ «A powerful class…» хоосон үг | ✓ | ✗ Жишээгүй | ✗ `export_to_csv`, `restock_automatically` байхгүй | **Засав #1** |
| 2 | `add_item` Raises | ✓ | ✓ | ✓ | ✓ | ✗ `DuplicateItemError` зохиомол; бодитоор нөөц **нэмэгддэг**, алдаа шиднэ гэдэг худал | **Засав #2** |
| 3 | `add_item` Returns | ✓ | ✓ | ✓ | ✓ | ✗ «database-д автоматаар хадгална» — зөвхөн санах ойд | **Засав #3** |
| 4 | `consume` Raises | ✓ | ✓ | ✓ | ✓ | ✗ `InsufficientStockError` → бодит нэр `OutOfStockError`; `ValueError` орхигдсон | **Засав #4** |
| 5 | `consume` Example | ✓ | ✓ | ✗ `inv` тодорхойгүй | ✗ Ажиллахгүй (doctest унана), `"flour"` — өөр домэйн өгөгдөл | ✗ Үр дүн `8` (10-2) нь тохируулгагүй | **Засав #5** |
| 6 | `low_stock` Returns | ✓ | ✓ | ✓ | ✓ | ✗ «нэрсийн жагсаалт» гэж бичсэн, бодит буцаалт `list[InventoryItem]` | **Засав #6** |
| 7 | `low_stock` Side-effect | ✗ | ✓ | ✓ | ✓ | ✗ `notify_chef()` и-мэйл илгээнэ гэсэн — огт байхгүй | **Засав #7** |
| 8 | `get_item` | ✗ docstring огт алга | – | – | – | – | **Нэмсэн** |
| 9 | Параметрийн тайлбар | ✗ «Minimum level.» | ✓ | ✗ | ✗ Нэгж, хязгаар (`> 0`) дурдаагүй | ✓ | Засав #8 |

## Хийсэн засварууд (≥ 2 шаардлага → 8 засвар)

| # | AI-ийн бичсэн | Засвар | Зарчим |
|---|---|---|---|
| 1 | `export_to_csv`, `restock_automatically`-г жагсаасан | Цэвэрлэж, бодит 4 метод + жишээгээр сольсон | Trustworthy |
| 2 | `Raises: DuplicateItemError` | `ValueError` (quantity ≤ 0); давхардвал нөөц нэмнэ гэж тайлбарласан | Trustworthy |
| 3 | «database-д автоматаар хадгална» | Устгасан (зөвхөн санах ой) | Trustworthy |
| 4 | `InsufficientStockError` | `OutOfStockError` + `ValueError` нэмсэн | Trustworthy |
| 5 | `inv.consume("flour", 2)` → `8` | `Гурил`, 10 kg → 3.5 зарцуулбал `6.5`; doctest-ээр баталгаажсан | Usable |
| 6 | Буцаалт: нэрсийн жагсаалт | `list[InventoryItem]`, эрэмбийн дүрэм | Clear |
| 7 | `notify_chef()` | Устгасан | Trustworthy |
| 8 | `min_level: Minimum level.` | «Энэ түвшнээс доош бол дуусч байна гэж үзнэ» | Explained |

## Use-Verify-Cite лог (Hallucination)

| Use (AI юу гэсэн) | Verify (хэрхэн шалгасан) | Cite / Үр дүн |
|---|---|---|
| `InventoryManager.export_to_csv(path)` | `grep -n export_to_csv kitchen/`; `hasattr(InventoryManager,"export_to_csv")` | ❌ **Invented API** — байхгүй. `tests/test_ai_hallucinations.py::test_ai_documented_methods_exist` |
| `InventoryManager.restock_automatically(supplier)` | Ижил | ❌ **Invented API** |
| `notify_chef()` | `hasattr` + grep | ❌ Ghost функц |
| `DuplicateItemError`, `InsufficientStockError` | `hasattr(kitchen, ...)` | ❌ Ghost exception (бодит: `OutOfStockError`) |
| «database-д хадгална» | `inventory.py` уншсан — `dict` л байна | ❌ Худал үйлдлийн мэдэгдэл |
| `add_item`, `consume`, `low_stock` | `inspect.getmembers` | ✅ Бодитоор байна |

**Дүн:** 6 hallucination (2 ghost метод, 1 ghost функц, 2 ghost exception, 1 худал side-effect).
