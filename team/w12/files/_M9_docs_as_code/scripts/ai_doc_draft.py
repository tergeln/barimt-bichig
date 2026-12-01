#!/usr/bin/env python3
"""AI draft pipeline (M9, Task 4): code diff -> doc draft -> Draft MR -> human review.

Хоёр горимтой:

  python scripts/ai_doc_draft.py draft   # MR-ийн кодын diff-ээс ноорог бэлтгэнэ
  python scripts/ai_doc_draft.py guard   # AI лог дахь Verify бөглөгдөөгүй бол унана

draft горим:
  1. MR-ийн diff-ийг (зөвхөн kitchen/*.py) уншиж, prompt-ыг prompt library-ийн загвараар бэлтгэнэ.
  2. ANTHROPIC_API_KEY байвал LLM-ээс Markdown ноорог авна. Байхгүй бол зөвхөн prompt-ыг
     artifact болгон хадгална (dry run).
  3. GITLAB_TOKEN байвал шинэ салбар дээр ноорог + AI логийн бичлэгийг commit хийж,
     «Draft:» MR нээж, AI_REVIEWER_IDS-д заасан багийн гишүүнийг reviewer болгоно.
  Скрипт хэзээ ч merge хийхгүй.

CI хувьсагч (Settings > CI/CD > Variables, masked):
  ANTHROPIC_API_KEY  (заавал биш)  LLM дуудлагад
  AI_MODEL           (заавал биш)  анхдагч: claude-sonnet-5-5
  GITLAB_TOKEN       (заавал биш)  Project access token, api scope, Developer эрх
  AI_REVIEWER_IDS    (заавал биш)  таслалаар тусгаарласан GitLab user ID
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / ".ai-draft"
AI_LOG = ROOT / "docs" / "project" / "ai-log.md"
PENDING = "ХҮЛЭЭГДЭЖ БАЙНА"
CODE_PATHS = ["kitchen/"]

PROMPT_TEMPLATE = """Чи Python төслийн баримт бичгийн редактор.
Доорх кодын diff-д үндэслэн docs/api/inventory.md хуудсанд оруулах өөрчлөлтийг Markdown-аар монголоор бич.

Дүрэм:
- Зөвхөн diff болон одоогийн хуудсанд байгаа мэдээллийг ашигла. Кодонд байхгүй метод, параметр, алдаа, хувилбарыг бүү зохио.
- Эргэлзээтэй мэдэгдлийг [ШАЛГАХ] гэж тэмдэглэ.
- «түүхий эд» гэсэн нэр томьёог хэрэглэ.
- Зөвхөн шинэчилсэн хэсгийг гарга, тайлбар бүү нэм.

## Одоогийн хуудас (docs/api/inventory.md)
{current_doc}

## Кодын diff
```diff
{diff}
```
"""


def sh(*args: str) -> str:
    return subprocess.run(args, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def code_diff() -> str:
    base = os.environ.get("CI_MERGE_REQUEST_DIFF_BASE_SHA") or sh("git", "merge-base", "HEAD", "origin/main").strip()
    return sh("git", "diff", f"{base}...HEAD", "--", *CODE_PATHS)


def call_llm(prompt: str) -> str | None:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    body = json.dumps({
        "model": os.environ.get("AI_MODEL", "claude-sonnet-5-5"),
        "max_tokens": 2000,
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages", data=body, method="POST",
        headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    return "".join(b.get("text", "") for b in data.get("content", []))


def gitlab(method: str, path: str, payload: dict | None = None) -> dict:
    url = f"{os.environ['CI_API_V4_URL']}/projects/{os.environ['CI_PROJECT_ID']}{path}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "PRIVATE-TOKEN": os.environ["GITLAB_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def log_row(entry_id: str, model: str, date: str, mr_ref: str, draft_path: str) -> str:
    prompt_ref = "PROMPT_TEMPLATE (`scripts/ai_doc_draft.py`) + MR diff"
    return (f"| {entry_id} | {model} | {date} | {prompt_ref} | {PENDING} | "
            f"`{draft_path}`, {mr_ref} | Review хүлээгдэж байна |\n")


def draft() -> int:
    OUT.mkdir(exist_ok=True)
    diff = code_diff()
    if not diff.strip():
        print("kitchen/ дотор кодын өөрчлөлт алга. Ноорог шаардлагагүй.")
        return 0
    current = (ROOT / "docs" / "api" / "inventory.md").read_text(encoding="utf-8")
    prompt = PROMPT_TEMPLATE.format(current_doc=current, diff=diff)
    (OUT / "prompt.md").write_text(prompt, encoding="utf-8")
    print(f"Prompt бэлэн: {OUT / 'prompt.md'} ({len(diff.splitlines())} мөр diff)")

    text = call_llm(prompt)
    if text is None:
        print("ANTHROPIC_API_KEY алга: dry run. Prompt-ыг artifact-аас аваад AI хэрэгсэлд гараар өгнө.")
        return 0

    iid = os.environ.get("CI_MERGE_REQUEST_IID", "local")
    date = dt.date.today().isoformat()
    model = os.environ.get("AI_MODEL", "claude-sonnet-5-5")
    draft_path = f"ai-drafts/mr-{iid}.md"   # docs/-оос гадна: review хийх хүртэл сайтад орохгүй
    header = (f"> **AI ноорог: review хийгээгүй.** {model}, {date}. AI лог: `docs/project/ai-log.md`.\n"
              f"> Reviewer кодтой тулгасны дараа `docs/api/inventory.md` руу шилжүүлнэ.\n\n")
    (OUT / "draft.md").write_text(header + text, encoding="utf-8")

    if not os.environ.get("GITLAB_TOKEN"):
        print("GITLAB_TOKEN алга: ноорог artifact-д хадгалагдсан, MR нээгээгүй.")
        return 0

    source = os.environ["CI_MERGE_REQUEST_SOURCE_BRANCH_NAME"]
    branch = f"ai-draft/mr-{iid}-{os.environ['CI_COMMIT_SHORT_SHA']}"
    log = AI_LOG.read_text(encoding="utf-8")
    rows = [l for l in log.splitlines() if l.startswith("| AI-")]
    entry_id = f"AI-{len(rows) + 1:02d}"
    marker = "\n`ai-doc-draft` job"
    new_log = log.replace(marker, log_row(entry_id, model, date, f"!{iid}", draft_path) + marker, 1)

    gitlab("POST", "/repository/commits", {
        "branch": branch, "start_branch": source,
        "commit_message": f"docs(ai): MR !{iid}-ийн AI ноорог ({entry_id}) [review шаардлагатай]",
        "actions": [
            {"action": "create", "file_path": draft_path, "content": (OUT / "draft.md").read_text(encoding="utf-8")},
            {"action": "update", "file_path": "docs/project/ai-log.md", "content": new_log},
        ],
    })
    reviewers = [int(x) for x in os.environ.get("AI_REVIEWER_IDS", "").split(",") if x.strip()]
    mr = gitlab("POST", "/merge_requests", {
        "source_branch": branch, "target_branch": source,
        "title": f"Draft: AI docs ноорог MR !{iid}-д",
        "description": (ROOT / ".gitlab" / "merge_request_templates" / "ai-draft.md").read_text(encoding="utf-8"),
        "labels": "ai-draft", "reviewer_ids": reviewers, "remove_source_branch": True,
    })
    print(f"Draft MR нээгдлээ: {mr.get('web_url')}  (автоматаар merge хийхгүй)")
    return 0


def guard() -> int:
    pending = [l for l in AI_LOG.read_text(encoding="utf-8").splitlines() if l.startswith("| AI-") and PENDING in l]
    if pending:
        print("AI логт шалгагдаагүй бичлэг байна. Verify баганыг бөглөсний дараа merge хийнэ:")
        print("\n".join(pending))
        return 1
    print("AI логийн бүх бичлэг шалгагдсан.")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "draft"
    sys.exit({"draft": draft, "guard": guard}[mode]())
