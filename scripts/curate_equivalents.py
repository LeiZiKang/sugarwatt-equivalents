#!/usr/bin/env python3
"""Bi-monthly SugarWatt Energy Equivalents curator powered by DeepSeek API.

Reads equivalents.json, asks DeepSeek (OpenAI-compatible chat completions API)
for 2-3 fresh, scientifically grounded bilingual entries, validates schema and
bounds strictly, updates equivalents.json and README.md, and writes pr-body.md.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "equivalents.json"
README_PATH = ROOT / "README.md"
PR_BODY_PATH = ROOT / "pr-body.md"

MAX_ITEMS = 32
API_URL = os.environ.get("DEEPSEEK_API_URL", "https://api.deepseek.com/chat/completions")
MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")


def call_deepseek(existing_items: list[dict]) -> dict:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "DEEPSEEK_API_KEY secret is not set. Add it under Settings -> Secrets and variables -> Actions."
        )

    existing_summary = [
        {"id": x["id"], "kwhPerUnit": x["kwhPerUnit"], "titleEn": x["titleEn"], "titleZh": x["titleZh"]}
        for x in existing_items
    ]
    need_retire = max(0, (len(existing_items) + 2) - MAX_ITEMS)

    system_prompt = (
        "You curate fun, scientifically grounded, bilingual (English + Simplified Chinese) "
        "real-world energy equivalents for the SugarWatt smart charger app. "
        "Return ONLY valid JSON with no markdown fences."
    )
    user_prompt = f"""Current catalog has {len(existing_items)} / {MAX_ITEMS} items:
{json.dumps(existing_summary, ensure_ascii=False, indent=2)}

Propose 2 fresh, fun, relatable real-world energy equivalents (e.g. trending gadgets, EVs, space, gaming, AI, everyday life) that do NOT duplicate existing items.
If total items would exceed {MAX_ITEMS}, include at least {need_retire} boring or overlapping existing IDs in "retireIds".

Strict rules for each item in "add":
- "id": unique snake_case string (1-40 chars, lowercase letters/digits/underscores)
- "symbol": valid Apple SF Symbol name compatible with macOS 14 / iOS 17 / watchOS 10 (e.g. "sparkles", "bolt.car.fill", "headphones", "camera.fill", "desktopcomputer", "lightbulb.fill", "microwave.fill", "fan.fill", "scooter", "battery.100percent")
- "kwhPerUnit": realistic positive number (0.0002 to 500)
- "titleEn": concise English plural label (e.g. "Steam Deck full charges")
- "titleZh": concise Simplified Chinese label starting with measure word (e.g. "次 Steam Deck 掌机满充")
- "unitEn": short English unit (e.g. "charges", "hrs", "cups", "km")
- "unitZh": short Chinese unit (e.g. "次", "小时", "杯", "公里")
- "minKwh": positive number <= kwhPerUnit * 1.5
- "maxKwh": optional positive number > minKwh (omit or null for large items)
- "rationale": 1-sentence physics/spec justification (used in PR description only, not stored in equivalents.json)

Return JSON object with exact shape:
{{
  "add": [ ... ],
  "retireIds": [ ... ]
}}"""

    payload = {
        "model": MODEL,
        "temperature": 0.7,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"DeepSeek API HTTP {e.code}: {err_body}") from e

    content = body["choices"][0]["message"]["content"]
    return json.loads(content)


def sanitize_item(raw: dict, seen_ids: set[str]) -> tuple[dict, str] | None:
    if not isinstance(raw, dict):
        return None
    item_id = str(raw.get("id", "")).strip()
    if not re.fullmatch(r"[a-z0-9_]{2,48}", item_id) or item_id in seen_ids:
        return None

    symbol = str(raw.get("symbol", "")).strip()
    if not re.fullmatch(r"[a-z0-9.]{2,64}", symbol):
        return None

    kwh = raw.get("kwhPerUnit")
    if not isinstance(kwh, (int, float)) or not math.isfinite(kwh) or not (0.0001 < kwh < 10000):
        return None

    cleaned: dict = {
        "id": item_id,
        "symbol": symbol,
        "kwhPerUnit": round(float(kwh), 6),
    }
    for key in ("titleEn", "titleZh", "unitEn", "unitZh"):
        val = str(raw.get(key, "")).strip()
        if not (1 <= len(val) <= 80):
            return None
        cleaned[key] = val

    min_kwh = raw.get("minKwh")
    if isinstance(min_kwh, (int, float)) and math.isfinite(min_kwh) and min_kwh >= 0:
        cleaned["minKwh"] = round(float(min_kwh), 6)

    max_kwh = raw.get("maxKwh")
    if isinstance(max_kwh, (int, float)) and math.isfinite(max_kwh) and max_kwh > 0:
        if "minKwh" not in cleaned or max_kwh > cleaned["minKwh"]:
            cleaned["maxKwh"] = round(float(max_kwh), 6)

    rationale = str(raw.get("rationale", "")).strip() or "Curated via DeepSeek API."
    return cleaned, rationale


def format_num(val: float) -> str:
    s = f"{val:.6f}".rstrip("0").rstrip(".")
    return s if s else "0"


def format_range(item: dict) -> str:
    min_v = item.get("minKwh")
    max_v = item.get("maxKwh")
    if min_v is not None and max_v is not None:
        return f"`{format_num(min_v)}` – `{format_num(max_v)}`"
    if min_v is not None:
        return f"`{format_num(min_v)}` +"
    return "Any"


def update_readme(items: list[dict]) -> None:
    readme = README_PATH.read_text(encoding="utf-8")
    header = "| ID | SF Symbol | `kwhPerUnit` | English | 简体中文 | Display Range (`kWh`) |\n| --- | --- | ---: | --- | --- | --- |"
    rows = [
        f"| `{x['id']}` | `{x['symbol']}` | `{format_num(x['kwhPerUnit'])}` | {x['titleEn']} | {x['titleZh']} | {format_range(x)} |"
        for x in items
    ]
    new_table = header + "\n" + "\n".join(rows)

    pattern = re.compile(
        r"(## Current Catalog \(\[`equivalents\.json`\]\(equivalents\.json\)\)\n\n)(.*?)(\n\n## Schema)",
        re.DOTALL,
    )
    if not pattern.search(readme):
        raise RuntimeError("Could not locate Current Catalog table section in README.md")

    updated = pattern.sub(rf"\1{new_table}\3", readme, count=1)
    README_PATH.write_text(updated, encoding="utf-8")


def main() -> int:
    existing = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    proposal = call_deepseek(existing)

    retire_ids = set(proposal.get("retireIds") or [])
    kept = [x for x in existing if x["id"] not in retire_ids]
    seen_ids = {x["id"] for x in kept}

    added: list[tuple[dict, str]] = []
    for raw in proposal.get("add") or []:
        if len(kept) + len(added) >= MAX_ITEMS:
            break
        res = sanitize_item(raw, seen_ids)
        if res:
            item, rationale = res
            seen_ids.add(item["id"])
            added.append((item, rationale))

    if not added:
        print("No valid new entries proposed; skipping update.", file=sys.stderr)
        return 1

    merged = kept + [item for item, _ in added]
    merged.sort(key=lambda x: x["kwhPerUnit"])

    JSON_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    update_readme(merged)

    lines = [
        "## Bi-Monthly Energy Equivalents Curation",
        "",
        f"Automatically curated **{len(added)}** new bilingual energy equivalents via DeepSeek (`{MODEL}`).",
        f"Catalog size: **{len(existing)} → {len(merged)}** (cap: {MAX_ITEMS}).",
        "",
        "### Added Entries",
    ]
    for item, rationale in added:
        lines.append(
            f"- **`{item['id']}`** (`{item['symbol']}`, `{format_num(item['kwhPerUnit'])} kWh`): "
            f"{item['titleEn']} / {item['titleZh']} — {rationale}"
        )
    if retire_ids & {x["id"] for x in existing}:
        retired_list = ", ".join(f"`{i}`" for i in sorted(retire_ids & {x["id"] for x in existing}))
        lines += ["", f"### Retired Entries", f"- {retired_list}"]

    lines += ["", "Review the diff and merge to publish to all SugarWatt apps automatically."]
    PR_BODY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Curated {len(added)} new entries; total is now {len(merged)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
