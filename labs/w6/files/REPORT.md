# Sprint 06 · Кодын баримтжуулалт ба AI аудит

**Оюутан:** Н.Тэргэл (23b1num0048) · **Хичээл:** ICSI438 · **Репо:** https://gitlab.com/tergeln/kitchen

**Нийтлэгдсэн баримт:** https://kitchen-fd6fdb.gitlab.io/index.html

## Хураангуй

`kitchen` багцын бүх нийтийн API-г reST docstring-оор баримтжуулж, GitLab CI-аар Sphinx сайт бүтээж GitLab Pages-д нийтэлсэн. AI-ийн бичсэн docstring-ийг Bhatti-ийн 5 зарчмаар шалгаж **6 hallucination** илрүүлж, тестээр автоматаар баригддаг болгосон.

| User story | Шаардлага | Нотолгоо | Төлөв |
|---|---|---|---|
| US-6.1 Docstring | Нийтийн тэмдэгт бүр: тайлбар, параметр, буцаах утга, алдаа, жишээ; дотоод функцийг тайлбарласан | `kitchen/inventory.py`: 4 класс, 4 метод, бүгд жишээтэй; `_normalize`-д «нийтийн API-д орохгүй» коммент | ✅ |
| US-6.2 CI/CD | Sphinx build CI-д, `-W`, GitLab Pages | `.gitlab-ci.yml`; `audit/sphinx_build.log` (build succeeded); сайт дээрх холбоос | ✅ |
| US-6.3 AI аудит | Гар ба AI diff, 5 зарчмын аудит, ≥1 зохиомол API | `audit/manual_vs_ai.diff`, `bhatti_audit_table.md` (8 засвар), 6 hallucination | ✅ |
| US-6.4 TODO → Issue | TODO-г Issue болгож `TODO(#N)` хэлбэрт | `technical_debt.md`, `TODO(#1)`, [Issue #1](https://gitlab.com/tergeln/kitchen/-/issues/1) | ✅ |

## UE-6 · 4 үе шат

| Үе шат | Юу хийсэн | Файл |
|---|---|---|
| (a) Гараар бичих | Нэг домэйн жишээг (Гурил, Өндөг) бүх docstring-д тууштай хэрэглэсэн | `manual_docstring.py` |
| (b) AI + аудит | Зөвхөн класс нэр өгч AI-аар бичүүлж, 9 мөрөөр аудит, 8 засвар | `audit/ai_generated.py`, `bhatti_audit_table.md` |
| (c) Sphinx | autodoc + napoleon + doctest, `-W` алдаагүй | `docs/source/`, `audit/sphinx_build.log` |
| (d) Hallucination тест | AI-ийн дурдсан метод, алдаа, функц бодитоор байгааг reflection-ээр шалгадаг | `tests/test_ai_hallucinations.py` |

## AI-ийн 6 hallucination

| AI юу гэсэн | Бодит байдал |
|---|---|
| `export_to_csv(path)` | Ийм метод байхгүй |
| `restock_automatically(supplier)` | Ийм метод байхгүй |
| `notify_chef()` и-мэйл илгээнэ | Ийм функц байхгүй |
| `DuplicateItemError` | Байхгүй; давхардвал нөөц нэмэгддэг |
| `InsufficientStockError` | Бодит нэр `OutOfStockError` |
| «database-д автоматаар хадгална» | Зөвхөн санах ойд (`dict`) |

## Тест

```text
$ python -m pytest --doctest-modules kitchen tests
22 passed, 3 xfailed
```

- **22 passed:** 8 docstring жишээ (doctest) + 13 үйлдлийн тест (`tests/test_inventory.py`) + 1 docstring-д зохиомол нэр байхгүйг шалгах тест.
- **3 xfailed:** AI хувилбарын hallucination-ийг илрүүлдэг тест. `strict=True` тул AI хувилбар «зөв» болж хувирвал тест улаан болно.

## Сайжруулалт (v0.2)

| Өөрчлөлт | Шалтгаан |
|---|---|
| `InventoryItem`, `UnknownItemError`, `OutOfStockError`-д жишээ нэмсэн | US-6.1: docstring бүр жишээтэй байх |
| `tests/test_inventory.py` (13 тест) нэмсэн | Docstring-ийн мэдэгдэл бүрийг кодоор баталгаажуулах |
| CI нэг job-д `--doctest-modules` + MR дээр ажилладаг болгосон | Merge хийхээс өмнө баригдана |
| Сайтын нүүр хуудсанд уншигч, суулгах, жишээ, алдааны хүснэгт нэмсэн | Нүүр хуудас хоосон байсан |
| `TODO(#12)` → `TODO(#1)`, Issue-ийн бүрэн тайлбар | #12 гэж байхгүй issue заасан нь өөрөө «худал коммент» байсан |
| Аудитын файлын дуусаагүй тэмдэглэлийг AI-ийн эх сурвалжаар сольсон | Ил тод байдал |

## Эргэцүүлэл

[reflection.md](reflection.md)-г үз.
