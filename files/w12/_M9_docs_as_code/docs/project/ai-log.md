---
title: AI лог
---

# AI лог (Use → Verify → Cite)

AI-аар бичсэн текст бүрт нэг бичлэг. Иш татаагүй AI текст хичээлийн бодлогыг зөрчинө.

| ID | Хэрэгсэл | Огноо | Промпт | Verify (юуг шалгасан) | Cite (хаана ашигласан) | Шийдвэр |
|---|---|---|---|---|---|---|
| AI-01 | Claude (Sprint 06) | 2026-10-12 | «Python класс `InventoryManager`-ийн бүх public метод дээр docstring бич.» | 6 hallucination олсон (`export_to_csv`, `notify_chef` г.м.), `tests/test_ai_hallucinations.py` | [Bhatti аудит](bhatti-audit.md), `kitchen/inventory.py` | Засвартай |
| AI-02 | Claude Opus 5.5 | 2026-11-23 | «Доорх кодонд үндэслэн README-ийн API хэсгийг монголоор бич. Кодонд байхгүйг бүү зохио, эргэлзээтэйг [ШАЛГАХ] гэж тэмдэглэ.» | 5 мэдэгдлийг кодтой тулгасан; «илүүдэл зай» алдааг зассан | `README.md`, [API](../api/inventory.md), MR !1 | Засвартай |
| AI-03 | Claude Opus 5.5 | 2026-11-30 | «Week 12 M9 лабын дагуу kitchen репод docs-as-code pipeline (MkDocs, Vale, lychee, GitLab CI, AI draft job) бэлтгэ.» | `mkdocs build --strict`, `vale docs/`, `lychee --offline`; кодын мэдэгдлүүдийг Python-оор ажиллуулж шалгасан; эвдэрсэн холбоос, хориотой үгийг санаатай оруулж job унахыг шалгасан | `docs/`, `mkdocs.yml`, `.gitlab-ci.yml`, `.vale.ini`, `styles/`, `scripts/ai_doc_draft.py` | Багийн review-ийн дараа merge |

`ai-doc-draft` job ажиллах бүрд шинэ бичлэгийг draft merge request дотор автоматаар нэмнэ. Reviewer нь Verify баганыг бөглөсний дараа л merge хийнэ.
