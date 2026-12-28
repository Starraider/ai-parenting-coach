#!/usr/bin/env python3
"""Manage optional caregiver profiles and shared family parenting agreements."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


IGNORED_FILES = {
    "README.md",
    "_template.md",
    "_family-agreements-template.md",
    "family-agreements.md",
}
AGREEMENTS_FILENAME = "family-agreements.md"
AGREEMENTS_TEMPLATE = "_family-agreements-template.md"


def default_caregivers_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "profiles" / "caregivers"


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
        "caregiver_id",
        "name",
        "role",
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
        elif key in {"created_at", "updated_at"} or re.search(r"[:#]", str(val)):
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


def agreements_info(caregivers_dir: Path) -> Tuple[bool, Optional[str]]:
    path = caregivers_dir / AGREEMENTS_FILENAME
    if path.is_file():
        return True, str(path)
    return False, None


def load_caregiver(path: Path) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    meta, body = split_frontmatter(text)
    caregiver_id = str(meta.get("caregiver_id") or path.stem)
    return {
        **meta,
        "caregiver_id": caregiver_id,
        "role": str(meta.get("role") or "parent"),
        "default_active": bool(meta.get("default_active", False)),
        "profile_path": str(path),
        "notes_preview": body.strip(),
    }


def load_all_caregivers(caregivers_dir: Path) -> List[Dict[str, Any]]:
    if not caregivers_dir.is_dir():
        return []
    caregivers: List[Dict[str, Any]] = []
    for path in sorted(caregivers_dir.glob("*.md")):
        if path.name in IGNORED_FILES or path.name.startswith("_"):
            continue
        caregivers.append(load_caregiver(path))
    return caregivers


def update_default_flags(caregivers_dir: Path, active_id: str, today_str: str) -> None:
    if not caregivers_dir.is_dir():
        return
    for path in sorted(caregivers_dir.glob("*.md")):
        if path.name in IGNORED_FILES or path.name.startswith("_"):
            continue
        meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
        cid = str(meta.get("caregiver_id") or path.stem)
        should_be_default = cid == active_id
        if bool(meta.get("default_active", False)) != should_be_default:
            meta["default_active"] = should_be_default
            meta["updated_at"] = today_str
            path.write_text(render_frontmatter(meta) + "\n\n" + body, encoding="utf-8")


def format_caregiver_text(caregiver: Dict[str, Any], include_body: bool = False) -> str:
    default_tag = " [default]" if caregiver.get("default_active") else ""
    lines = [
        f"{caregiver['name']} ({caregiver['caregiver_id']}){default_tag}",
        f"  Role: {caregiver.get('role', 'parent')}",
        f"  File: {caregiver['profile_path']}",
    ]
    if include_body and caregiver.get("notes_preview"):
        lines.append("")
        lines.append(caregiver["notes_preview"])
    return "\n".join(lines)


def cmd_list(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers = load_all_caregivers(caregivers_dir)
    has_agreements, agreements_path = agreements_info(caregivers_dir)

    if args.format == "json":
        slim = [{k: v for k, v in c.items() if k != "notes_preview"} for c in caregivers]
        print(
            json.dumps(
                {
                    "caregivers": slim,
                    "has_family_agreements": has_agreements,
                    "family_agreements_path": agreements_path,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    if not caregivers:
        print(f"No caregiver profiles configured (optional) in {caregivers_dir}.")
    else:
        for idx, c in enumerate(caregivers):
            if idx > 0:
                print("")
            print(format_caregiver_text(c, include_body=False))
    if has_agreements:
        print(f"\nFamily agreements: {agreements_path}")
    else:
        print("\nFamily agreements: not initialized (optional)")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers = load_all_caregivers(caregivers_dir)
    has_agreements, agreements_path = agreements_info(caregivers_dir)
    agreements_content: Optional[str] = None
    if args.include_agreements and has_agreements and agreements_path:
        agreements_content = Path(agreements_path).read_text(encoding="utf-8").strip()

    if not caregivers:
        if args.caregiver:
            print(
                f"ERROR: Caregiver {args.caregiver!r} not found. No caregiver profiles exist in {caregivers_dir}.",
                file=sys.stderr,
            )
            return 1
        if args.format == "json":
            payload: Dict[str, Any] = {
                "configured": False,
                "ambiguous": False,
                "caregiver": None,
                "available": [],
                "has_family_agreements": has_agreements,
                "family_agreements_path": agreements_path,
            }
            if args.include_agreements:
                payload["family_agreements_content"] = agreements_content
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        else:
            print("No caregiver profiles configured (optional).")
            if agreements_content:
                print("")
                print(agreements_content)
        return 0

    target: Optional[Dict[str, Any]] = None
    if args.caregiver:
        key = args.caregiver.strip().lower()
        matches = [
            c
            for c in caregivers
            if c["caregiver_id"].lower() == key or str(c.get("name", "")).lower() == key
        ]
        if len(matches) == 1:
            target = matches[0]
        elif not matches:
            available = ", ".join(c["caregiver_id"] for c in caregivers)
            print(
                f"ERROR: Caregiver {args.caregiver!r} not found. Available: {available}",
                file=sys.stderr,
            )
            return 1
        else:
            print(
                f"ERROR: Ambiguous caregiver selector {args.caregiver!r}. Use caregiver_id.",
                file=sys.stderr,
            )
            return 1
    elif len(caregivers) == 1:
        target = caregivers[0]
    else:
        defaults = [c for c in caregivers if c.get("default_active")]
        if len(defaults) == 1:
            target = defaults[0]
        else:
            available_list = [
                {"caregiver_id": c["caregiver_id"], "name": c.get("name", c["caregiver_id"])}
                for c in caregivers
            ]
            if args.format == "json":
                payload = {
                    "configured": True,
                    "ambiguous": True,
                    "caregiver": None,
                    "available": available_list,
                    "has_family_agreements": has_agreements,
                    "family_agreements_path": agreements_path,
                }
                if args.include_agreements:
                    payload["family_agreements_content"] = agreements_content
                print(json.dumps(payload, indent=2, ensure_ascii=False))
            else:
                names = ", ".join(f"{c['name']} ({c['caregiver_id']})" for c in available_list)
                print(
                    "Multiple caregiver profiles exist and no unique default_active is set. "
                    f"Available: {names}"
                )
                if agreements_content:
                    print("")
                    print(agreements_content)
            return 0

    if args.format == "json":
        payload = {
            "configured": True,
            "ambiguous": False,
            "caregiver": target,
            "available": [
                {"caregiver_id": c["caregiver_id"], "name": c.get("name", c["caregiver_id"])}
                for c in caregivers
            ],
            "has_family_agreements": has_agreements,
            "family_agreements_path": agreements_path,
        }
        if args.include_agreements:
            payload["family_agreements_content"] = agreements_content
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        print(format_caregiver_text(target, include_body=True))
        if agreements_content:
            print("\n---\n")
            print(agreements_content)
    return 0


def cmd_create(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers_dir.mkdir(parents=True, exist_ok=True)

    caregiver_id = slugify(args.slug if args.slug else args.name)
    if caregiver_id in {"family-agreements", "readme"}:
        raise ValueError(f"Reserved caregiver slug: {caregiver_id!r}")
    out_path = caregivers_dir / f"{caregiver_id}.md"
    if out_path.exists() and not args.overwrite:
        print(
            f"ERROR: Caregiver profile already exists at {out_path}. Pass --overwrite to replace it.",
            file=sys.stderr,
        )
        return 1

    today_str = dt.date.today().isoformat()
    make_default = bool(args.default)

    meta: Dict[str, Any] = {
        "caregiver_id": caregiver_id,
        "name": args.name.strip(),
        "role": (args.role or "parent").strip(),
        "default_active": make_default,
        "created_at": today_str,
        "updated_at": today_str,
    }

    strengths = args.strengths.strip() if args.strengths else "Update with your natural parenting strengths."
    growth_edges = (
        args.growth_edges.strip()
        if args.growth_edges
        else "Update with 1–2 self-identified areas you want to practice (never complaints about a partner)."
    )
    triggers = args.triggers.strip() if args.triggers else "Update with moments that stress or rush you most."
    habit = args.habit.strip() if args.habit else "No active micro-habit selected yet."
    tone = args.tone.strip() if args.tone else "Warm, practical, and concise."

    body = f"""# Caregiver Profile: {meta['name']}

> Self-authored profile reflecting **my own** parenting strengths, triggers, and growth edges.

## Natural Strengths

- {strengths}

## Growth Edges & Hard Moments

- {growth_edges}

## Personal Triggers

- {triggers}

## Current Practice Habit

- {habit}

## Preferred Coaching Tone

- {tone}

## Notes

- No additional notes yet.
"""
    out_path.write_text(render_frontmatter(meta) + "\n\n" + body, encoding="utf-8")

    if make_default:
        update_default_flags(caregivers_dir, caregiver_id, today_str)

    created = load_caregiver(out_path)
    if args.format == "json":
        print(json.dumps(created, indent=2, ensure_ascii=False))
    else:
        print(f"Saved caregiver profile: {out_path}")
        print(format_caregiver_text(created, include_body=False))
    return 0


def cmd_set_default(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers = load_all_caregivers(caregivers_dir)
    if not caregivers:
        print(f"ERROR: No caregiver profiles found in {caregivers_dir}.", file=sys.stderr)
        return 1

    key = args.caregiver.strip().lower()
    matches = [c for c in caregivers if c["caregiver_id"].lower() == key]
    if not matches:
        available = ", ".join(c["caregiver_id"] for c in caregivers)
        print(
            f"ERROR: Caregiver slug {args.caregiver!r} not found. Available: {available}",
            file=sys.stderr,
        )
        return 1

    target_id = matches[0]["caregiver_id"]
    today_str = dt.date.today().isoformat()
    update_default_flags(caregivers_dir, target_id, today_str)
    print(f"Default active caregiver set to: {target_id}")
    return 0


def cmd_init_agreements(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers_dir.mkdir(parents=True, exist_ok=True)
    out_path = caregivers_dir / AGREEMENTS_FILENAME
    if out_path.exists() and not args.overwrite:
        print(
            f"ERROR: Family agreements already exist at {out_path}. Pass --overwrite to replace them.",
            file=sys.stderr,
        )
        return 1

    today_str = dt.date.today().isoformat()
    template_path = default_caregivers_dir() / AGREEMENTS_TEMPLATE
    if template_path.is_file():
        content = template_path.read_text(encoding="utf-8")
        content = content.replace('updated_at: "YYYY-MM-DD"', f'updated_at: "{today_str}"')
    else:
        content = (
            f'---\ntype: family-agreements\nupdated_at: "{today_str}"\n---\n\n'
            "# Family Parenting Agreements\n\n"
            "## Shared Household Non-Negotiables (3–5 Core Rules)\n\n- Update together.\n\n"
            "## Areas Where Different Styles Are Welcome\n\n- Update together.\n\n"
            "## Tag-Team & Tap-Out Signals\n\n- Update together.\n\n"
            "## Private Debrief Habit\n\n- Update together.\n"
        )
    out_path.write_text(content, encoding="utf-8")
    if args.format == "json":
        print(json.dumps({"family_agreements_path": str(out_path), "updated_at": today_str}, indent=2))
    else:
        print(f"Initialized family agreements: {out_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Manage optional caregiver profiles and shared family parenting agreements."
    )
    parser.add_argument(
        "--caregivers-dir",
        default=str(default_caregivers_dir()),
        help="Directory holding caregiver profile Markdown files (default: <repo>/profiles/caregivers).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List all stored caregiver profiles.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="Show the active or named caregiver profile (non-fatal if unconfigured/ambiguous).")
    p_show.add_argument("--caregiver", help="Caregiver slug or name.")
    p_show.add_argument("--include-agreements", action="store_true", help="Include family-agreements.md content when present.")
    p_show.add_argument("--format", choices=("text", "json"), default="text")
    p_show.set_defaults(func=cmd_show)

    p_create = sub.add_parser("create", help="Create a new optional caregiver profile.")
    p_create.add_argument("--name", required=True, help="Caregiver's first name or nickname.")
    p_create.add_argument("--role", default="parent", help="Role label (e.g., parent, mom, dad, caregiver).")
    p_create.add_argument("--slug", help="Optional custom caregiver_id slug.")
    p_create.add_argument("--strengths", help="Self-identified natural strengths.")
    p_create.add_argument("--growth-edges", help="Self-identified growth edges or hard moments.")
    p_create.add_argument("--triggers", help="Personal triggers (fatigue, whining, rushing, etc.).")
    p_create.add_argument("--habit", help="Optional current 1-week micro-habit.")
    p_create.add_argument("--tone", help="Optional preferred coaching tone.")
    p_create.add_argument("--default", action="store_true", help="Mark as the default_active caregiver.")
    p_create.add_argument("--overwrite", action="store_true", help="Overwrite an existing same-slug profile.")
    p_create.add_argument("--format", choices=("text", "json"), default="text")
    p_create.set_defaults(func=cmd_create)

    p_def = sub.add_parser("set-default", help="Switch the default_active caregiver profile.")
    p_def.add_argument("--caregiver", required=True, help="Caregiver slug (caregiver_id) to mark as default.")
    p_def.set_defaults(func=cmd_set_default)

    p_agr = sub.add_parser("init-agreements", help="Create family-agreements.md from the template.")
    p_agr.add_argument("--overwrite", action="store_true", help="Overwrite existing family-agreements.md.")
    p_agr.add_argument("--format", choices=("text", "json"), default="text")
    p_agr.set_defaults(func=cmd_init_agreements)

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
