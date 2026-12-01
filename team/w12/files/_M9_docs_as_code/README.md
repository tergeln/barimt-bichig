# Kitchen: гал тогооны агуулахын модуль

Тогооны түүхий эдийн нөөцийг бүртгэх, зарцуулах, дуусч буй түүхий эдийг илрүүлэх Python модуль.

Баримт бичгийн сайт (GitLab Pages): [kitchen-fd6fdb.gitlab.io](https://kitchen-fd6fdb.gitlab.io)

## Хавтасны бүтэц

```text
kitchen/                  Python модуль
tests/                    pytest тест
docs/                     Бүх баримт бичиг (Markdown, MkDocs)
├── requirements/         Шаардлага, техникийн өр
├── architecture/         Архитектур, Mermaid диаграм (.mmd эх файлтай)
├── api/                  API лавлах
├── user-guide/           Хэрэглэгчийн гарын авлага, хувь нэмэр оруулах
├── project/              AI лог, аудит, ретроспектив, өөрчлөлтийн түүх
└── source/               Sphinx docstring лавлах (site/reference/ руу build хийгдэнэ)
styles/Kitchen/           Vale дүрэм: хориотой үг, нэр томьёоны толь
scripts/ai_doc_draft.py   AI draft pipeline
mkdocs.yml                Сайтын тохиргоо, навигаци
.gitlab-ci.yml            test → lint → build → check → deploy
```

## Хувь нэмэр оруулах

1. `main`-ээс салбар үүсгэнэ (`main` хамгаалагдсан, шууд push хийхгүй).
2. `docs/` доторх Markdown-ыг засна, шинэ хуудсыг `mkdocs.yml`-ийн `nav`-д нэмнэ.
3. Шалгана:

   ```bash
   pip install -r requirements-docs.txt
   mkdocs serve          # http://127.0.0.1:8000
   vale docs/
   ```

4. Merge request нээж, багийн гишүүнийг reviewer болгоно. Pipeline ногоон, reviewer зөвшөөрсний дараа merge.

Дэлгэрэнгүй: [docs/user-guide/contributing.md](docs/user-guide/contributing.md)

## Pipeline

| Үе шат | Job | MR | `main` | Tag |
|---|---|---|---|---|
| test | `docstring-tests` | ✓ | ✓ | |
| lint | `vale-lint` | ✓ | ✓ | |
| build | `docs-build` (MkDocs + Sphinx) | ✓ | ✓ | ✓ |
| check | `link-check-internal`, `link-check-external`, `ai-review-guard` | ✓ | ✓ | |
| deploy | `pages` | | ✓ | |
| deploy | `docs-snapshot` | | | ✓ |
| ai | `ai-doc-draft` (гараар) | ✓ | | |

### Гадаад холбоосын шийдвэр

- **Дотоод холбоос** эвдэрвэл pipeline **унана** (`link-check-internal`).
- **Гадаад холбоос** эвдэрвэл зөвхөн **анхааруулна** (`link-check-external`, `allow_failure: true`). Шалтгаан: гадаад сайт түр унтарснаас болж баримт бичгийн merge хаагдах ёсгүй. Анхааруулгыг долоо хоног бүр шалгана.

### AI draft pipeline

`ai-doc-draft` job нь MR-ийн кодын diff-ээс prompt бэлтгэж, ноорог бичүүлээд **Draft** MR нээнэ. Автоматаар merge хийхгүй. AI логийн Verify багана бөглөгдөх хүртэл `ai-review-guard` pipeline-ийг унагаана. Тохиргоо: `scripts/ai_doc_draft.py`-ийн эхний тайлбар.

## Хувилбар

Баримт бичгийн хувилбарыг tag-аар тэмдэглэнэ: `v1.0.0-docs`. Tag бүрд `docs-snapshot` job хөлдөөсөн хуулбарыг хадгална. Түүх: [docs/project/changelog.md](docs/project/changelog.md)

## Тест

```bash
pip install pytest
python -m doctest kitchen/inventory.py
python -m pytest tests -v
```

---

*AI ашигласан тухай: API хэсгийг Claude Opus 5.5 (2026-11-23), pipeline-ийн тохиргоог Claude Opus 5.5 (2026-11-30) ноороглосон. Бичлэг: [docs/project/ai-log.md](docs/project/ai-log.md) (AI-02, AI-03).*
