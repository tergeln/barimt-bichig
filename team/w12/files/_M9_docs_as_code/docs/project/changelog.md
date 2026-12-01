---
title: Өөрчлөлтийн түүх
---

# Өөрчлөлтийн түүх

Хувилбар бүрийг Git tag-аар тэмдэглэнэ. Tag push хийхэд CI `docs-snapshot` job нь тухайн үеийн сайтыг artifact болгон хадгална.

## v1.0.0-docs (2026-11-30)

- Бүх баримт бичгийг `docs/` доор Markdown болгон нэгтгэв (requirements, architecture, api, user-guide).
- MkDocs сайт, GitLab Pages руу автоматаар нийтлэх CI нэмэв. Sphinx лавлах `reference/` дэд хавтаст шилжив.
- Vale хэв маягийн шалгалт, lychee холбоос шалгалт нэмэв.
- AI draft job (`ai-doc-draft`) нэмэв: зөвхөн draft MR нээнэ, автоматаар merge хийхгүй.

## README: API хэсэг (2026-11-23)

- README-д API хэсэг нэмэв (`adf94493`), холбоосыг MR !1-ээр засав.

## Sprint 06 (2026-10-12)

- docstrings, Sphinx, CI (`c26fe758`).
