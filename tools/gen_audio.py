#!/usr/bin/env python3
"""Generate missing term audio files with edge-tts.

Run from the book folder:
    python tools/gen_audio.py
    python tools/gen_audio.py --only-overrides --backup

Install first:             pip install edge-tts

Creates, for each unique Arabic term:
  audio/term-en-{slug}.mp3     English term   (en-US-AriaNeural)
  audio/term-{slug}.mp3        Arabic term    (ar-EG-SalmaNeural)
  audio/term-def-{slug}.mp3    Arabic meaning (ar-EG-SalmaNeural)

pronunciation_overrides.json (in the project root) can override the text and/or
voice used for a term. The key must be the exact Arabic term from content.js.
Supported fields: en_say, en_voice, ar_say, ar_voice, def_say, def_voice.
An empty or missing field means "use the current text and voice".

Flags:
  --only-overrides  Regenerate only terms present in pronunciation_overrides.json.
                    Overridden terms are regenerated even if their MP3s exist.
  --kind {all,en,ar,def}
                    Generate only one kind of file. "ar" means the Arabic term
                    only (term-{slug}.mp3), without the English name or definition.
  --force           Regenerate even when a non-empty MP3 already exists.
  --backup          Copy each existing MP3 into audio_backup/ before overwriting it.

Existing non-empty files are skipped for terms without overrides; failed files
are retried; 5 run in parallel.
"""

import argparse
import asyncio
import json
import re
import shutil
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

try:
    import edge_tts
except ImportError:
    edge_tts = None

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content.js"
AUDIO = ROOT / "audio"
OVERRIDES = ROOT / "pronunciation_overrides.json"
BACKUP = ROOT / "audio_backup"
EN_VOICE = "en-US-AriaNeural"
AR_VOICE = "ar-EG-SalmaNeural"
PARALLEL = 5
RETRIES = 3

TERM_RE = re.compile(
    r'\{\s*ar:\s*"((?:\\.|[^"\\])*)"\s*,\s*en:\s*"((?:\\.|[^"\\])*)"\s*,\s*def:\s*"((?:\\.|[^"\\])*)"',
    re.S,
)


def unescape(raw):
    try:
        return json.loads('"' + raw + '"')
    except Exception:
        return raw.replace('\\"', '"').replace("\\'", "'")


def slug(s):
    s = re.sub(r"\s+", "_", str(s).strip())
    return re.sub(r'[\\/:*?"<>|]', "", s)


def load_terms():
    text = CONTENT.read_text(encoding="utf-8")
    terms, seen = [], set()
    for ar, en, de in TERM_RE.findall(text):
        ar, en, de = unescape(ar), unescape(en), unescape(de)
        key = slug(ar)
        if not key or key in seen:
            continue
        seen.add(key)
        terms.append((key, ar, en, de))
    return terms


def load_overrides():
    if not OVERRIDES.exists():
        return {}
    try:
        data = json.loads(OVERRIDES.read_text(encoding="utf-8"))
    except Exception as exc:
        sys.exit(f"Invalid pronunciation_overrides.json: {exc}")
    if not isinstance(data, dict):
        sys.exit("pronunciation_overrides.json must contain a JSON object")
    for ar, entry in data.items():
        if not isinstance(entry, dict):
            sys.exit(f"Override for {ar!r} must be a JSON object")
    return data


def pick(entry, field, default):
    value = entry.get(field, "")
    if value is None:
        return default
    value = str(value).strip()
    return value if value else default


def targets(terms, overrides=None, only_overrides=False, kind="all", force_all=False):
    overrides = overrides or {}
    jobs = []
    for key, ar, en, de in terms:
        if only_overrides and ar not in overrides:
            continue
        entry = overrides.get(ar, {})
        en_say = pick(entry, "en_say", en)
        en_voice = pick(entry, "en_voice", EN_VOICE)
        ar_say = pick(entry, "ar_say", ar)
        ar_voice = pick(entry, "ar_voice", AR_VOICE)
        def_say = pick(entry, "def_say", de)
        def_voice = pick(entry, "def_voice", AR_VOICE)
        force = bool(entry) or force_all
        candidates = [
            ("en", f"term-en-{key}.mp3", en_say, en_voice),
            ("ar", f"term-{key}.mp3", ar_say, ar_voice),
            ("def", f"term-def-{key}.mp3", def_say, def_voice),
        ]
        for item_kind, name, say, voice in candidates:
            if kind in ("all", item_kind):
                jobs.append((name, say, voice, force))
    return jobs


def backup_existing(path):
    BACKUP.mkdir(parents=True, exist_ok=True)
    dest = BACKUP / path.name
    if dest.exists():
        i = 1
        while True:
            dest = BACKUP / f"{path.stem}.bak{i}{path.suffix}"
            if not dest.exists():
                break
            i += 1
    shutil.copy2(path, dest)
    return dest


async def make_one(job, sem, stats, do_backup):
    name, text, voice, force = job
    if not text.strip():
        return
    path = AUDIO / name
    if path.exists() and path.stat().st_size > 0 and not force:
        stats["skip"] += 1
        return
    async with sem:
        if path.exists() and path.stat().st_size > 0 and not force:
            stats["skip"] += 1
            return
        if do_backup and path.exists():
            dest = backup_existing(path)
            stats["backed_up"].append(str(dest))
        for attempt in range(1, RETRIES + 1):
            try:
                await edge_tts.Communicate(text, voice).save(str(path))
                if path.exists() and path.stat().st_size > 0:
                    stats["made"] += 1
                    stats["generated_files"].append(str(path))
                    return
                raise RuntimeError("empty output")
            except Exception as exc:
                if attempt == RETRIES:
                    stats["failed"] += 1
                    stats["errors"].append(f"{name}: {exc}")
                else:
                    await asyncio.sleep(0.5 * attempt)


async def run(jobs, do_backup):
    sem = asyncio.Semaphore(PARALLEL)
    stats = {
        "made": 0,
        "skip": 0,
        "failed": 0,
        "errors": [],
        "backed_up": [],
        "generated_files": [],
    }
    await asyncio.gather(*(make_one(j, sem, stats, do_backup) for j in jobs))
    return stats


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument(
        "--only-overrides",
        action="store_true",
        help="regenerate only terms listed in pronunciation_overrides.json",
    )
    p.add_argument(
        "--kind",
        choices=("all", "en", "ar", "def"),
        default="all",
        help="generate only one kind of term file (default: all)",
    )
    p.add_argument(
        "--force",
        action="store_true",
        help="regenerate files even when they already exist and are non-empty",
    )
    p.add_argument(
        "--backup",
        action="store_true",
        help="copy each existing MP3 into audio_backup/ before overwriting it",
    )
    return p.parse_args(argv)


def main(argv=None):
    if edge_tts is None:
        sys.exit("edge-tts is missing. Install it with: pip install edge-tts")
    args = parse_args(argv)
    terms = load_terms()
    if not terms:
        sys.exit("No terms found in content.js")
    overrides = load_overrides()
    if args.only_overrides and not overrides:
        sys.exit("--only-overrides was given but pronunciation_overrides.json is empty/missing")
    AUDIO.mkdir(parents=True, exist_ok=True)
    jobs = targets(terms, overrides, args.only_overrides, args.kind, args.force)
    if not jobs:
        sys.exit("No jobs selected")
    stats = asyncio.run(run(jobs, args.backup))
    print(
        f"terms: {len(terms)} | overrides: {len(overrides)} | selected files: {len(jobs)} "
        f"| generated: {stats['made']} | skipped: {stats['skip']} | failed: {stats['failed']}"
    )
    if stats["backed_up"]:
        print("backed up:")
        for p in stats["backed_up"]:
            print("  " + p)
    if stats["generated_files"]:
        print("regenerated:")
        for p in stats["generated_files"]:
            print("  " + p)
    for err in stats["errors"][:5]:
        print("  ERROR " + err)


if __name__ == "__main__":
    main()
