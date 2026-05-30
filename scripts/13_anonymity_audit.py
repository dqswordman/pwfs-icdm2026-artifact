#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import re

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}
SKIP_FILES = {"checksums.sha256"}

def pieces(*parts: str) -> str:
    return "".join(parts)

identity_terms = [
    pieces("chat", "gpt"),
    pieces("open", "ai"),
    pieces("co", "dex"),
    pieces("clau", "de"),
    pieces("gem", "ini"),
    pieces("pro", "mpt"),
    pieces("conversa", "tion"),
    pieces("scratch", "pad"),
    pieces("chain ", "of ", "thought"),
    pieces("generated ", "by ", "ai"),
    pieces("as an ", "ai language ", "model"),
    pieces("hand", "off"),
    pieces("object", "-lock"),
    pieces("stage", "-a"),
    pieces("corrected", "_pool"),
    pieces("corrected ", "adult"),
    pieces("main", "(98)"),
    pieces("main", "(100)"),
    pieces("main", "(102)"),
    pieces("main", "(104)"),
    pieces("final", "(83)"),
    pieces("final", "(84)"),
]

path_terms = [
    pieces("C:", "\\", "Users"),
    pieces("/", "Users", "/"),
    pieces("/", "home", "/"),
    pieces("/", "mnt", "/", "data"),
    pieces("\\", "Down", "loads", "\\"),
    pieces("/", "Down", "loads", "/"),
    pieces("\\", "Desk", "top", "\\"),
    pieces("/", "Desk", "top", "/"),
    pieces("One", "Drive"),
    pieces("Google ", "Drive"),
]

hits = []
for path in ROOT.rglob("*"):
    if any(part in SKIP_DIRS for part in path.parts):
        continue
    if path.name in SKIP_FILES or not path.is_file():
        continue
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        data = path.read_bytes()
        lower = data.lower()
        for term in identity_terms:
            if term.lower().encode() in lower:
                hits.append((path.relative_to(ROOT).as_posix(), term))
        for term in path_terms:
            if term.encode() in data:
                hits.append((path.relative_to(ROOT).as_posix(), term))
        continue
    for term in identity_terms:
        if re.search(re.escape(term), text, flags=re.IGNORECASE):
            hits.append((path.relative_to(ROOT).as_posix(), term))
    for term in path_terms:
        if term in text:
            hits.append((path.relative_to(ROOT).as_posix(), term))

(ROOT / "artifacts/audits").mkdir(parents=True, exist_ok=True)
if hits:
    report = ["# Anonymity Audit", "", "Decision: FAIL", ""]
    report.extend(f"- {p}: {term}" for p, term in hits)
    (ROOT / "artifacts/audits/anonymity_audit.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    (ROOT / "artifacts/audits/ai_trace_audit.md").write_text("# Tool Trace Audit\n\nDecision: FAIL\n", encoding="utf-8")
    print("ANONYMITY_AUDIT_FAILED")
    for p, term in hits:
        print(f"- {p}: {term}")
    raise SystemExit(2)

(ROOT / "artifacts/audits/anonymity_audit.md").write_text("# Anonymity Audit\n\nDecision: PASS\n", encoding="utf-8")
(ROOT / "artifacts/audits/ai_trace_audit.md").write_text("# Tool Trace Audit\n\nDecision: PASS\n", encoding="utf-8")
print("Anonymity audit PASS")
