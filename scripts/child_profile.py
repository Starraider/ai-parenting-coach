#!/usr/bin/env python3
"""Manage stored child profiles and compute live age and developmental stage."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


IGNORED_FILES = {"README.md", "_template.md"}

STAGE_BANDS: List[Tuple[int, Optional[int], str, str]] = [
    (0, 11, "infancy", "Infancy (0–12 months)"),
    (12, 35, "toddlerhood", "Toddlerhood (1–3 years)"),
    (36, 71, "early-childhood", "Early Childhood (3–5 years)"),
    (72, 119, "middle-childhood", "Middle Childhood (6–9 years)"),
    (120, 143, "pre-adolescence", "Pre-Adolescence (10–12 years)"),
    (144, None, "adolescence", "Adolescence (13–17+ years)"),
]

DEFAULT_PRONOUNS = {
    "female": "she/her",
    "girl": "she/her",
    "male": "he/him",
    "boy": "he/him",
    "non-binary": "they/them",
    "nonbinary": "they/them",
}


def default_profiles_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "profiles"


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug:
        raise ValueError(f"Could not generate a valid slug from: {value!r}")
    return slug


def parse_scalar(raw: str) -> Any:
    value = raw.strip()
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def split_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Profile file is missing starting YAML frontmatter delimiter '---'.")
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError("Profile file is missing closing YAML frontmatter delimiter '---'.")

    meta: Dict[str, Any] = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        meta[key.strip()] = parse_scalar(raw_val)
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    return meta, body


def render_frontmatter(meta: Dict[str, Any]) -> str:
    ordered_keys = [
        "child_id",
        "name",
        "birth_date",
        "birth_date_estimated",
        "gender",
        "pronouns",
        "preferred_language",
        "default_active",
        "created_at",
        "updated_at",
    ]
    lines = ["---"]
    for key in ordered_keys:
        if key not in meta:
            continue
        val = meta[key]
        if isinstance(val, bool):
            formatted = "true" if val else "false"
        elif key in {"birth_date", "created_at", "updated_at"} or re.search(r"[:#]", str(val)):
            formatted = json.dumps(str(val), ensure_ascii=False)
        else:
            formatted = str(val)
        lines.append(f"{key}: {formatted}")
    for key, val in meta.items():
        if key not in ordered_keys:
            if isinstance(val, bool):
                formatted = "true" if val else "false"
            else:
                formatted = str(val)
            lines.append(f"{key}: {formatted}")
    lines.append("---")
    return "\n".join(lines)


def parse_birth_date(birth_date_str: str) -> Tuple[int, int, Optional[int]]:
    text = str(birth_date_str).strip()
    m_month = re.fullmatch(r"(\d{4})-(\d{2})", text)
    if m_month:
        year, month = int(m_month.group(1)), int(m_month.group(2))
        if not 1 <= month <= 12:
            raise ValueError(f"Invalid birth month in {text!r}. Expected YYYY-MM.")
        return year, month, None
    m_day = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text)
    if m_day:
        year, month, day = int(m_day.group(1)), int(m_day.group(2)), int(m_day.group(3))
        dt.date(year, month, day)  # validates calendar date
        return year, month, day
    raise ValueError(f"Invalid birth_date format {text!r}. Expected YYYY-MM or YYYY-MM-DD.")


def compute_age_and_stage(
    birth_date_str: str, today: Optional[dt.date] = None
) -> Dict[str, Any]:
    ref = today or dt.date.today()
    year, month, day = parse_birth_date(birth_date_str)
    total_months = (ref.year - year) * 12 + (ref.month - month)
    if day is not None and ref.day < day:
        total_months -= 1
    total_months = max(0, total_months)
    years, months = divmod(total_months, 12)

    stage_id, stage_label = STAGE_BANDS[-1][2], STAGE_BANDS[-1][3]
    next_stage_id: Optional[str] = None
    next_stage_label: Optional[str] = None
    months_until_next: Optional[int] = None
    for idx, (min_m, max_m, sid, slabel) in enumerate(STAGE_BANDS):
        if total_months >= min_m and (max_m is None or total_months <= max_m):
            stage_id, stage_label = sid, slabel
            if idx + 1 < len(STAGE_BANDS):
                next_min_m, _, next_sid, next_slabel = STAGE_BANDS[idx + 1]
                next_stage_id = next_sid
                next_stage_label = next_slabel
                months_until_next = max(0, next_min_m - total_months)
            break

    if years == 0:
        age_display = f"{months} month{'s' if months != 1 else ''}"
    elif months == 0:
        age_display = f"{years} year{'s' if years != 1 else ''}"
    else:
        age_display = (
            f"{years} year{'s' if years != 1 else ''}, "
            f"{months} month{'s' if months != 1 else ''}"
        )

    return {
        "age_years": years,
        "age_months": months,
        "age_total_months": total_months,
        "age_display": age_display,
        "developmental_stage": stage_id,
        "developmental_stage_label": stage_label,
        "next_developmental_stage": next_stage_id,
        "next_developmental_stage_label": next_stage_label,
        "months_until_next_stage": months_until_next,
    }


def load_profile(path: Path, today: Optional[dt.date] = None) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    meta, body = split_frontmatter(text)
    child_id = str(meta.get("child_id") or path.stem)
    birth_date = str(meta.get("birth_date") or "")
    age_info = compute_age_and_stage(birth_date, today=today)
    return {
        **meta,
        "child_id": child_id,
        "default_active": bool(meta.get("default_active", False)),
        "birth_date_estimated": bool(meta.get("birth_date_estimated", False)),
        "profile_path": str(path),
        **age_info,
        "notes_preview": body.strip(),
    }


def load_all_profiles(profiles_dir: Path, today: Optional[dt.date] = None) -> List[Dict[str, Any]]:
    if not profiles_dir.is_dir():
        return []
    profiles: List[Dict[str, Any]] = []
    for path in sorted(profiles_dir.glob("*.md")):
        if path.name in IGNORED_FILES or path.name.startswith("_"):
            continue
        profiles.append(load_profile(path, today=today))
    return profiles


def infer_pronouns(gender: str, explicit: Optional[str]) -> str:
    if explicit and explicit.strip():
        return explicit.strip()
    return DEFAULT_PRONOUNS.get(gender.strip().lower(), "they/them")


def estimate_birth_date(years: int, months: int, today: Optional[dt.date] = None) -> str:
    if years < 0 or months < 0:
        raise ValueError("Age years and months must be non-negative.")
    ref = today or dt.date.today()
    total_ref = ref.year * 12 + (ref.month - 1)
    total_birth = total_ref - (years * 12 + months)
    byear, bmonth0 = divmod(total_birth, 12)
    return f"{byear:04d}-{bmonth0 + 1:02d}"


def update_default_flags(profiles_dir: Path, active_child_id: str, today_str: str) -> None:
    if not profiles_dir.is_dir():
        return
    for path in sorted(profiles_dir.glob("*.md")):
        if path.name in IGNORED_FILES or path.name.startswith("_"):
            continue
        meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
        cid = str(meta.get("child_id") or path.stem)
        should_be_default = cid == active_child_id
        if bool(meta.get("default_active", False)) != should_be_default:
            meta["default_active"] = should_be_default
            meta["updated_at"] = today_str
            path.write_text(render_frontmatter(meta) + "\n\n" + body, encoding="utf-8")


def format_profile_text(profile: Dict[str, Any], include_body: bool = False) -> str:
    est = " (estimated)" if profile.get("birth_date_estimated") else ""
    default_tag = " [default]" if profile.get("default_active") else ""
    lines = [
        f"{profile['name']} ({profile['child_id']}){default_tag}",
        f"  Age: {profile['age_display']} | Birth date: {profile.get('birth_date')}{est}",
        f"  Stage: {profile['developmental_stage_label']} [{profile['developmental_stage']}]",
        f"  Gender/Pronouns: {profile.get('gender')} ({profile.get('pronouns')})",
        f"  Language: {profile.get('preferred_language', 'en')}",
        f"  File: {profile['profile_path']}",
    ]
    months_next = profile.get("months_until_next_stage")
    if months_next is not None and months_next <= 3:
        unit = "month" if months_next == 1 else "months"
        lines.insert(
            3,
            f"  Upcoming transition: {profile['next_developmental_stage_label']} in {months_next} {unit}",
        )
    if include_body and profile.get("notes_preview"):
        lines.append("")
        lines.append(profile["notes_preview"])
    return "\n".join(lines)


def cmd_list(args: argparse.Namespace) -> int:
    profiles_dir = Path(args.profiles_dir).expanduser().resolve()
    profiles = load_all_profiles(profiles_dir)
    if args.format == "json":
        slim = [
            {k: v for k, v in p.items() if k != "notes_preview"}
            for p in profiles
        ]
        print(json.dumps(slim, indent=2, ensure_ascii=False))
        return 0
    if not profiles:
        print(f"No child profiles found in {profiles_dir}.")
        print("Run `python3 scripts/child_profile.py create --help` to create one.")
        return 0
    for idx, p in enumerate(profiles):
        if idx > 0:
            print("")
        print(format_profile_text(p, include_body=False))
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    profiles_dir = Path(args.profiles_dir).expanduser().resolve()
    profiles = load_all_profiles(profiles_dir)
    if not profiles:
        print(
            f"ERROR: No child profiles found in {profiles_dir}. Run setup-child-profile first.",
            file=sys.stderr,
        )
        return 1

    target: Optional[Dict[str, Any]] = None
    if args.child:
        key = args.child.strip().lower()
        matches = [
            p
            for p in profiles
            if p["child_id"].lower() == key or str(p.get("name", "")).lower() == key
        ]
        if len(matches) == 1:
            target = matches[0]
        elif not matches:
            available = ", ".join(p["child_id"] for p in profiles)
            print(
                f"ERROR: Child {args.child!r} not found. Available profiles: {available}",
                file=sys.stderr,
            )
            return 1
        else:
            print(f"ERROR: Ambiguous child selector {args.child!r}. Use child_id.", file=sys.stderr)
            return 1
    elif len(profiles) == 1:
        target = profiles[0]
    else:
        defaults = [p for p in profiles if p.get("default_active")]
        if len(defaults) == 1:
            target = defaults[0]
        else:
            available = ", ".join(p["child_id"] for p in profiles)
            print(
                "ERROR: Multiple profiles exist and no unique default_active profile is set. "
                f"Pass --child <slug> or run set-default. Available: {available}",
                file=sys.stderr,
            )
            return 1

    if args.format == "json":
        print(json.dumps(target, indent=2, ensure_ascii=False))
    else:
        print(format_profile_text(target, include_body=True))
    return 0


def cmd_create(args: argparse.Namespace) -> int:
    profiles_dir = Path(args.profiles_dir).expanduser().resolve()
    profiles_dir.mkdir(parents=True, exist_ok=True)
    existing = load_all_profiles(profiles_dir)

    child_id = slugify(args.slug if args.slug else args.name)
    out_path = profiles_dir / f"{child_id}.md"
    if out_path.exists() and not args.overwrite:
        print(
            f"ERROR: Profile already exists at {out_path}. Pass --overwrite to replace it.",
            file=sys.stderr,
        )
        return 1

    today = dt.date.today()
    today_str = today.isoformat()

    if args.birth_date:
        parse_birth_date(args.birth_date)
        birth_date = args.birth_date.strip()
        estimated = False
    else:
        birth_date = estimate_birth_date(args.age_years, args.age_months or 0, today=today)
        estimated = True

    pronouns = infer_pronouns(args.gender, args.pronouns)
    is_first = not any(p["child_id"] != child_id for p in existing)
    make_default = bool(args.default or is_first)

    meta: Dict[str, Any] = {
        "child_id": child_id,
        "name": args.name.strip(),
        "birth_date": birth_date,
        "birth_date_estimated": estimated,
        "gender": args.gender.strip(),
        "pronouns": pronouns,
        "preferred_language": (args.language or "en").strip(),
        "default_active": make_default,
        "created_at": today_str,
        "updated_at": today_str,
    }

    notes_block = args.notes.strip() if args.notes else "No additional notes yet."
    body = f"""# Child Profile: {meta['name']}

## Temperament & Sensitivities

- Update with observations (e.g., energy level, sensitivity to transitions or noise).

## Interests & Motivators

- Update with favorite play, topics, or ways {pronouns.split('/')[0]} enjoys contributing.

## Current Focus Areas

- Update with current habits or challenges you are working on.

## What Works Well

- Update with scripts, visual cues, or routines that reliably help.

## Known Triggers

- Update with common friction moments (hunger, after-school fatigue, abrupt transitions).

## Notes & History

- {notes_block}
"""
    out_path.write_text(render_frontmatter(meta) + "\n\n" + body, encoding="utf-8")

    if make_default:
        update_default_flags(profiles_dir, child_id, today_str)

    created = load_profile(out_path, today=today)
    if args.format == "json":
        print(json.dumps(created, indent=2, ensure_ascii=False))
    else:
        print(f"Saved profile: {out_path}")
        print(format_profile_text(created, include_body=False))
    return 0


def cmd_set_default(args: argparse.Namespace) -> int:
    profiles_dir = Path(args.profiles_dir).expanduser().resolve()
    profiles = load_all_profiles(profiles_dir)
    if not profiles:
        print(f"ERROR: No child profiles found in {profiles_dir}.", file=sys.stderr)
        return 1

    key = args.child.strip().lower()
    matches = [p for p in profiles if p["child_id"].lower() == key]
    if not matches:
        available = ", ".join(p["child_id"] for p in profiles)
        print(
            f"ERROR: Child slug {args.child!r} not found. Available: {available}",
            file=sys.stderr,
        )
        return 1

    target_id = matches[0]["child_id"]
    today_str = dt.date.today().isoformat()
    update_default_flags(profiles_dir, target_id, today_str)
    print(f"Default active child set to: {target_id}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Manage stored child profiles with live age and developmental stage calculation."
    )
    parser.add_argument(
        "--profiles-dir",
        default=str(default_profiles_dir()),
        help="Directory holding child profile Markdown files (default: <repo>/profiles).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List all stored child profiles.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="Show the active or named child profile.")
    p_show.add_argument("--child", help="Child slug or name. Auto-selects if omitted and unambiguous.")
    p_show.add_argument("--format", choices=("text", "json"), default="text")
    p_show.set_defaults(func=cmd_show)

    p_create = sub.add_parser("create", help="Create a new child profile.")
    p_create.add_argument("--name", required=True, help="Child's first name or nickname.")
    p_create.add_argument("--gender", required=True, help="Child's gender (e.g., female, male, non-binary).")
    age_group = p_create.add_mutually_exclusive_group(required=True)
    age_group.add_argument("--birth-date", help="Birth month/year (YYYY-MM) or date (YYYY-MM-DD).")
    age_group.add_argument("--age-years", type=int, help="Current age in years (estimates YYYY-MM).")
    p_create.add_argument("--age-months", type=int, default=0, help="Additional months when using --age-years.")
    p_create.add_argument("--slug", help="Optional custom child_id slug.")
    p_create.add_argument("--pronouns", help="Optional pronouns (inferred from gender if omitted).")
    p_create.add_argument("--language", default="en", help="Preferred coaching language code (default: en).")
    p_create.add_argument("--default", action="store_true", help="Mark as the default_active child.")
    p_create.add_argument("--notes", help="Optional initial note.")
    p_create.add_argument("--overwrite", action="store_true", help="Overwrite an existing same-slug profile.")
    p_create.add_argument("--format", choices=("text", "json"), default="text")
    p_create.set_defaults(func=cmd_create)

    p_def = sub.add_parser("set-default", help="Switch the default_active child profile.")
    p_def.add_argument("--child", required=True, help="Child slug (child_id) to mark as default.")
    p_def.set_defaults(func=cmd_set_default)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
