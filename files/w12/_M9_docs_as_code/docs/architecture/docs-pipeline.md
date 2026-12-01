---
title: Docs-as-code pipeline
---

# Docs-as-code pipeline

Эх файл: [`docs-pipeline.mmd`](docs-pipeline.mmd)

```mermaid
flowchart LR
    MR[Merge request] --> T[test: doctest, pytest]
    MR --> L[lint: Vale]
    L --> B[build: MkDocs + Sphinx]
    B --> C1[check: дотоод холбоос, алдаа бол унана]
    B --> C2[check: гадаад холбоос, анхааруулга]
    C1 --> MAIN{main руу merge}
    MAIN --> D[deploy: GitLab Pages]
    TAG[Git tag vX.Y.Z] --> S[docs-snapshot artifact]
```

| Үе шат | Job | Merge request | `main` push | Tag |
|---|---|---|---|---|
| test | `docstring-tests` | ✓ | ✓ | |
| lint | `vale-lint` | ✓ | ✓ | |
| build | `docs-build` | ✓ | ✓ | ✓ |
| check | `link-check-internal` | ✓ (алдаа бол унана) | ✓ | |
| check | `link-check-external` | ✓ (анхааруулга) | ✓ | |
| deploy | `pages` | | ✓ | |
| deploy | `docs-snapshot` | | | ✓ |
| ai | `ai-doc-draft` | гараар | | |

## Гадаад холбоосын шийдвэр

Дотоод холбоос эвдэрвэл pipeline **унана**. Гадаад холбоос эвдэрвэл зөвхөн **анхааруулна** (`allow_failure: true`), учир нь гадаад сайт түр унтарснаас болж баримт бичгийн merge хаагдах ёсгүй.
