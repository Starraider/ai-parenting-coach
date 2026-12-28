#!/usr/bin/env python3
"""Manage optional caregiver profiles and split household/cross-household agreements."""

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
    "_cross-household-agreements-template.md",
    "_household-agreements-template.md",
    "family-agreements.md",
    "cross-household-agreements.md",
}
AGREEMENTS_FILENAME = "family-agreements.md"
AGREEMENTS_TEMPLATE = "_family-agreements-template.md"
CROSS_HOUSEHOLD_FILENAME = "cross-household-agreements.md"
CROSS_HOUSEHOLD_TEMPLATE = "_cross-household-agreements-template.md"
HOUSEHOLD_TEMPLATE = "_household-agreements-template.md"
HOUSEHOLD_FILE_RE = re.compile(r"^household-(.+)-agreements\.md$")

FAMILY_STRUCTURES = (
    "single-household",
    "blended-cooperative",
    "blended-parallel",
    "separated-single-parent",
)
HOUSEHOLD_MODES = ("couple", "blended-couple", "single-parent")
RELATIONSHIP_STAGES = ("early-bonding", "transitioning", "established")


def default_caregivers_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "profiles" / "caregivers"


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if not slug:
        raise ValueError(f"Could not generate a valid slug from: {value!r}")
    return slug


def is_caregiver_profile_file(path: Path) -> bool:
    name = path.name
    if name in IGNORED_FILES or name.startswith("_"):
        return False
    if HOUSEHOLD_FILE_RE.match(name):
        return False
    return True


def is_reserved_caregiver_slug(slug: str) -> bool:
    if slug in {"family-agreements", "cross-household-agreements", "readme"}:
        return True
    if slug.startswith("household-") and slug.endswith("-agreements"):
        return True
    return False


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


def try_split_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    try:
        return split_frontmatter(text)
    except ValueError:
        return {}, text


def render_frontmatter(meta: Dict[str, Any]) -> str:
    ordered_keys = [
        "caregiver_id",
        "name",
        "role",
        "household_id",
        "relationship_stage",
        "default_active",
        "created_at",
        "updated_at",
    ]
    lines = ["---"]
    for key in ordered_keys:
        if key not in meta or meta[key] is None or meta[key] == "":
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
            if val is None or val == "":
                continue
            if isinstance(val, bool):
                formatted = "true" if val else "false"
            else:
                formatted = str(val)
            lines.append(f"{key}: {formatted}")
    lines.append("---")
    return "\n".join(lines)


def load_agreements_info(
    caregivers_dir: Path, include_content: bool = False
) -> Dict[str, Any]:
    cross_path = caregivers_dir / CROSS_HOUSEHOLD_FILENAME
    has_cross = cross_path.is_file()
    family_structure: Optional[str] = None
    coparenting_mode: Optional[str] = None
    cross_content: Optional[str] = None

    if has_cross:
        raw_cross = cross_path.read_text(encoding="utf-8").strip()
        cross_meta, _ = try_split_frontmatter(raw_cross)
        fs_val = cross_meta.get("family_structure")
        cm_val = cross_meta.get("coparenting_mode")
        family_structure = str(fs_val) if fs_val else None
        coparenting_mode = str(cm_val) if cm_val else None
        if include_content:
            cross_content = raw_cross

    household_agreements: List[Dict[str, Any]] = []
    household_content: Dict[str, str] = {}
    if caregivers_dir.is_dir():
        for path in sorted(caregivers_dir.glob("household-*-agreements.md")):
            match = HOUSEHOLD_FILE_RE.match(path.name)
            if not match:
                continue
            raw_hh = path.read_text(encoding="utf-8").strip()
            hh_meta, _ = try_split_frontmatter(raw_hh)
            hh_id = str(hh_meta.get("household_id") or match.group(1))
            hh_label = str(hh_meta.get("household_label") or hh_id)
            hh_mode = str(hh_meta.get("household_mode") or "couple")
            household_agreements.append(
                {
                    "household_id": hh_id,
                    "household_label": hh_label,
                    "household_mode": hh_mode,
                    "path": str(path),
                }
            )
            if include_content:
                household_content[hh_id] = raw_hh

    legacy_path = caregivers_dir / AGREEMENTS_FILENAME
    has_legacy = legacy_path.is_file()
    legacy_content: Optional[str] = None
    if has_legacy and include_content:
        legacy_content = legacy_path.read_text(encoding="utf-8").strip()

    info: Dict[str, Any] = {
        "family_structure": family_structure,
        "coparenting_mode": coparenting_mode,
        "cross_household_agreements_path": str(cross_path) if has_cross else None,
        "household_agreements": household_agreements,
        "has_family_agreements": bool(has_cross or household_agreements or has_legacy),
        "family_agreements_path": str(legacy_path) if has_legacy else None,
    }
    if include_content:
        info["cross_household_agreements_content"] = cross_content
        info["household_agreements_content"] = household_content
        info["family_agreements_content"] = legacy_content
    return info


def load_caregiver(path: Path) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    meta, body = split_frontmatter(text)
    caregiver_id = str(meta.get("caregiver_id") or path.stem)
    household_val = meta.get("household_id")
    stage_val = meta.get("relationship_stage")
    return {
        **meta,
        "caregiver_id": caregiver_id,
        "role": str(meta.get("role") or "parent"),
        "household_id": str(household_val) if household_val else None,
        "relationship_stage": str(stage_val) if stage_val else None,
        "default_active": bool(meta.get("default_active", False)),
        "profile_path": str(path),
        "notes_preview": body.strip(),
    }


def load_all_caregivers(caregivers_dir: Path) -> List[Dict[str, Any]]:
    if not caregivers_dir.is_dir():
        return []
    caregivers: List[Dict[str, Any]] = []
    for path in sorted(caregivers_dir.glob("*.md")):
        if not is_caregiver_profile_file(path):
            continue
        caregivers.append(load_caregiver(path))
    return caregivers


def group_households(caregivers: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    for c in caregivers:
        hh_id = c.get("household_id") or "primary"
        grouped.setdefault(hh_id, []).append(
            {
                "caregiver_id": c["caregiver_id"],
                "name": c.get("name", c["caregiver_id"]),
                "role": c.get("role", "parent"),
                "relationship_stage": c.get("relationship_stage"),
            }
        )
    return grouped


def update_default_flags(caregivers_dir: Path, active_id: str, today_str: str) -> None:
    if not caregivers_dir.is_dir():
        return
    for path in sorted(caregivers_dir.glob("*.md")):
        if not is_caregiver_profile_file(path):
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
    ]
    if caregiver.get("household_id"):
        lines.append(f"  Household: {caregiver['household_id']}")
    if caregiver.get("relationship_stage"):
        lines.append(f"  Relationship stage: {caregiver['relationship_stage']}")
    lines.append(f"  File: {caregiver['profile_path']}")
    if include_body and caregiver.get("notes_preview"):
        lines.append("")
        lines.append(caregiver["notes_preview"])
    return "\n".join(lines)


def format_agreements_text_blocks(
    agreements: Dict[str, Any], selected_household_id: Optional[str] = None
) -> List[str]:
    blocks: List[str] = []
    cross_content = agreements.get("cross_household_agreements_content")
    if cross_content:
        blocks.append(cross_content)
    hh_content_map: Dict[str, str] = agreements.get("household_agreements_content") or {}
    if selected_household_id and selected_household_id in hh_content_map:
        blocks.append(hh_content_map[selected_household_id])
    elif hh_content_map:
        for hh_id in sorted(hh_content_map):
            blocks.append(hh_content_map[hh_id])
    legacy_content = agreements.get("family_agreements_content")
    if legacy_content:
        blocks.append(legacy_content)
    return blocks


def cmd_list(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers = load_all_caregivers(caregivers_dir)
    if args.household:
        hh_filter = slugify(args.household)
        caregivers = [c for c in caregivers if (c.get("household_id") or "primary") == hh_filter]
    agreements = load_agreements_info(caregivers_dir, include_content=False)
    households = group_households(caregivers)

    if args.format == "json":
        slim = [{k: v for k, v in c.items() if k != "notes_preview"} for c in caregivers]
        payload = {
            "caregivers": slim,
            "households": households,
            **agreements,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not caregivers:
        print(f"No caregiver profiles configured (optional) in {caregivers_dir}.")
    else:
        for idx, c in enumerate(caregivers):
            if idx > 0:
                print("")
            print(format_caregiver_text(c, include_body=False))

    if agreements["family_structure"]:
        mode_note = f" ({agreements['coparenting_mode']})" if agreements["coparenting_mode"] else ""
        print(f"\nFamily structure: {agreements['family_structure']}{mode_note}")
    if agreements["cross_household_agreements_path"]:
        print(f"Cross-household agreements: {agreements['cross_household_agreements_path']}")
    if agreements["household_agreements"]:
        print("Household agreements:")
        for hh in agreements["household_agreements"]:
            print(f"  - {hh['household_label']} ({hh['household_id']}, {hh['household_mode']}): {hh['path']}")
    if agreements["family_agreements_path"]:
        print(f"Legacy family agreements: {agreements['family_agreements_path']}")
    if not agreements["has_family_agreements"]:
        print("\nFamily agreements: not initialized (optional)")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers = load_all_caregivers(caregivers_dir)
    hh_filter = slugify(args.household) if args.household else None
    if hh_filter:
        caregivers_in_scope = [
            c for c in caregivers if (c.get("household_id") or "primary") == hh_filter
        ]
    else:
        caregivers_in_scope = caregivers

    agreements = load_agreements_info(caregivers_dir, include_content=bool(args.include_agreements))
    households = group_households(caregivers)

    def build_payload(
        configured: bool,
        ambiguous: bool,
        target_caregiver: Optional[Dict[str, Any]],
        avail: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        available_list = [
            {
                "caregiver_id": c["caregiver_id"],
                "name": c.get("name", c["caregiver_id"]),
                "role": c.get("role", "parent"),
                "household_id": c.get("household_id"),
                "relationship_stage": c.get("relationship_stage"),
            }
            for c in avail
        ]
        data: Dict[str, Any] = {
            "configured": configured,
            "ambiguous": ambiguous,
            "caregiver": target_caregiver,
            "available": available_list,
            "households": households,
            **agreements,
        }
        return data

    if not caregivers_in_scope:
        if args.caregiver:
            print(
                f"ERROR: Caregiver {args.caregiver!r} not found. No matching caregiver profiles exist in {caregivers_dir}.",
                file=sys.stderr,
            )
            return 1
        if args.format == "json":
            print(json.dumps(build_payload(False, False, None, []), indent=2, ensure_ascii=False))
        else:
            print("No caregiver profiles configured (optional).")
            if args.include_agreements:
                for block in format_agreements_text_blocks(agreements, hh_filter):
                    print("")
                    print(block)
        return 0

    target: Optional[Dict[str, Any]] = None
    if args.caregiver:
        key = args.caregiver.strip().lower()
        matches = [
            c
            for c in caregivers_in_scope
            if c["caregiver_id"].lower() == key or str(c.get("name", "")).lower() == key
        ]
        if len(matches) == 1:
            target = matches[0]
        elif not matches:
            available = ", ".join(c["caregiver_id"] for c in caregivers_in_scope)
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
    elif len(caregivers_in_scope) == 1:
        target = caregivers_in_scope[0]
    else:
        defaults = [c for c in caregivers_in_scope if c.get("default_active")]
        if len(defaults) == 1:
            target = defaults[0]
        else:
            if args.format == "json":
                print(
                    json.dumps(
                        build_payload(True, True, None, caregivers_in_scope),
                        indent=2,
                        ensure_ascii=False,
                    )
                )
            else:
                names = ", ".join(
                    f"{c['name']} ({c['caregiver_id']})" for c in caregivers_in_scope
                )
                print(
                    "Multiple caregiver profiles exist and no unique default_active is set. "
                    f"Available: {names}"
                )
                if args.include_agreements:
                    for block in format_agreements_text_blocks(agreements, hh_filter):
                        print("")
                        print(block)
            return 0

    selected_hh = hh_filter or target.get("household_id")
    if args.format == "json":
        print(
            json.dumps(
                build_payload(True, False, target, caregivers),
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(format_caregiver_text(target, include_body=True))
        if args.include_agreements:
            for block in format_agreements_text_blocks(agreements, selected_hh):
                print("\n---\n")
                print(block)
    return 0


def cmd_create(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers_dir.mkdir(parents=True, exist_ok=True)

    caregiver_id = slugify(args.slug if args.slug else args.name)
    if is_reserved_caregiver_slug(caregiver_id):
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
    if args.household:
        meta["household_id"] = slugify(args.household)
    if args.relationship_stage:
        meta["relationship_stage"] = args.relationship_stage

    strengths = (
        args.strengths.strip()
        if args.strengths
        else "Update with your natural parenting strengths."
    )
    growth_edges = (
        args.growth_edges.strip()
        if args.growth_edges
        else "Update with 1–2 self-identified areas you want to practice (never complaints about a partner)."
    )
    triggers = (
        args.triggers.strip()
        if args.triggers
        else "Update with moments that stress or rush you most."
    )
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


def render_cross_household_content(structure: str, today_str: str) -> Tuple[str, str]:
    if structure == "blended-cooperative":
        mode = "cooperative-cross-household"
        template_path = default_caregivers_dir() / CROSS_HOUSEHOLD_TEMPLATE
        if template_path.is_file():
            content = template_path.read_text(encoding="utf-8")
            content = content.replace('updated_at: "YYYY-MM-DD"', f'updated_at: "{today_str}"')
            return mode, content
        content = f"""---
type: cross-household-agreements
family_structure: blended-cooperative
coparenting_mode: {mode}
updated_at: "{today_str}"
---

# Cross-Household Agreements

## Shared Cross-Household Goals (2–4 Priorities)

- Add 2–4 child-centered priorities both homes agree to support.

## Consistent Safety & Health Minimums

- Car seats/helmets, medications, allergies, and urgent health updates.

## Areas Where Each Home Sets Its Own Style

- Meals, chore order, bedtime books, weekend flexibility.

## Handoff & Communication Protocol

- Preferred channel, logistics-only pickups, and calm response window.

## Transition-Day Reset

- First 30–60 minutes after switching homes: snack, warm connection, low demands.

## Joint 2-Week Experiment Log

- Topic / check-in date / observable outcome.
"""
        return mode, content

    if structure in {"blended-parallel", "separated-single-parent"}:
        mode = "parallel-parenting"
        scenario_label = (
            "Blended Family — Parallel Parenting"
            if structure == "blended-parallel"
            else "Separated Single Parent — Parallel Parenting"
        )
        content = f"""---
type: cross-household-agreements
family_structure: {structure}
coparenting_mode: {mode}
updated_at: "{today_str}"
---

# Cross-Household Boundaries ({scenario_label})

> This file covers **practical coordination boundaries only**. Never create a profile for a non-participating parent and never record blame, diagnoses, or legal/custody strategy notes here.

## Neutral Cross-Household Context (Factual Only)

- **Custody / transition rhythm:** e.g., alternating weekends, Sunday 6:00 PM drop-off.
- **Participating adults in this system:** List only consenting adults using this system.

## Sphere-of-Control Boundaries

- **Must coordinate (safety & health):** e.g., medications, allergies, urgent illness, school pickups/events.
- **Accept & buffer (cannot control in the other home):** e.g., bedtime timing, screen rules, snack choices, chore methods. Focus energy on warm, predictable consistency inside this home.

## Low-Conflict Written Communication Protocol

> Practical heuristic (`Tier 3`): Keep written coordination **Brief, Informative, Neutral, and Firm**.

- **Channel:** e.g., written text, email, or co-parenting calendar app.
- **Non-urgent response window:** e.g., reply once within 24–48 hours; do not take emotional bait or debate parenting philosophy.
- **Safety boundary:** If threats, coercion, or abuse appear, pause routine coaching and use mediator/legal/crisis support.

## Transition-Day Decompression Routine

- First 30–60 minutes after returning: snack, hydration, warm low-demand connection, zero interrogation about the other house.
- Ease back into expectations calmly (expect mild switching fatigue or missing the other parent).

## Child-Facing Neutral Scripts ("Different Houses, Different Rules")

- *"Different houses have different rules. In our house, we put screens away at 7:00."*
- *"You're allowed to miss them—and I'm glad you're here with me now."*
"""
        return mode, content

    mode = "single-household"
    content = f"""---
type: cross-household-agreements
family_structure: single-household
coparenting_mode: {mode}
updated_at: "{today_str}"
---

# Cross-Household Agreements (Single Household)

> Currently configured for a **single household**. Store internal rules in `household-primary-agreements.md` (via `python3 scripts/caregiver_profile.py init-household --household primary --mode couple`).

If your family transitions to a two-household or blended setup later, re-run `init-cross-household --structure <blended-cooperative|blended-parallel|separated-single-parent> --overwrite`.
"""
    return mode, content


def render_household_content(
    household_id: str, household_label: str, household_mode: str, today_str: str
) -> str:
    if household_mode == "blended-couple":
        template_path = default_caregivers_dir() / HOUSEHOLD_TEMPLATE
        if template_path.is_file():
            content = template_path.read_text(encoding="utf-8")
            content = content.replace("household_id: home-a", f"household_id: {household_id}")
            content = content.replace(
                'household_label: "Home A"',
                f"household_label: {json.dumps(household_label, ensure_ascii=False)}",
            )
            content = content.replace(
                "# Household Agreements: Home A", f"# Household Agreements: {household_label}"
            )
            content = content.replace('updated_at: "YYYY-MM-DD"', f'updated_at: "{today_str}"')
            return content
        role_section = """## Stepparent & Biological Parent Role Clarity

- **Primary discipline lead:** Biological parent leads major discipline and sensitive talks during `early-bonding`.
- **Stepparent role:** Build warm trust (Special Time, shared interests) and uphold agreed house rules calmly.
- **When pushback happens ("You're not my real mom/dad!"):** Stay warm and hold the rule without taking it personally; biological parent backs the rule."""
        team_section = """## Tag-Team & Tap-Out Signals

- *Tap-out request:* "I'm going to grab some water—can you take over for two minutes?"
- *Backing-up phrase:* "I hear you're upset. The rule stays the same, and I'll sit right here with you.\""""
        debrief_section = """## Private Adult Debrief Habit

- Pause disagreements in front of the child and check in **privately later when calm** (5-minute check-in after bedtime)."""
    elif household_mode == "single-parent":
        role_section = """## One-Household Consistency & Bandwidth

- Focus on **3–4 sustainable non-negotiables** rather than perfection.
- Protect **post-handoff decompression** and count progress by days **in this home**, never unbroken calendar streaks."""
        team_section = """## Solo De-Escalation Pause Plan & Support Network

- **60-second safety pause:** Make the child physically safe, step briefly away if needed, do 3 slow 4s-in / 6s-out breaths, and return to repair.
- **External support contacts:** List 1–2 trusted relatives, friends, neighbors, or sitter backups for exhausted weeks."""
        debrief_section = """## Weekly Self-Check Habit

- One calm 5-minute check-in per week: celebrate 1 small win and pick 1 low-friction tweak (never self-blame for doing solo parenting under real constraints)."""
    else:
        role_section = """## Caregiver Role Balance

- Share core follow-through and protected 1-on-1 connection time flexibly based on schedules and energy."""
        team_section = """## Tag-Team & Tap-Out Signals

- *Tap-out request:* "I'm going to grab some water—can you take over for two minutes?"
- *Backing-up phrase:* "I hear you're upset. The rule stays the same, and I'll sit right here with you.\""""
        debrief_section = """## Private Adult Debrief Habit

- Pause disagreements in front of the child and check in **privately later when calm** (5-minute check-in after bedtime)."""

    label_json = json.dumps(household_label, ensure_ascii=False)
    return f"""---
type: household-agreements
household_id: {household_id}
household_label: {label_json}
household_mode: {household_mode}
updated_at: "{today_str}"
---

# Household Agreements: {household_label}

Internal parenting guide for **this household only**. Kept separate from `cross-household-agreements.md` so each home aligns privately on daily flow and role clarity.

## Household Non-Negotiables (3–5 Core Rules)

- Safety: e.g., hands and bodies stay safe (no hitting, throwing at people).
- Screens: e.g., agreed daily cutoff and timer warning before shutoff.
- Bedtime / Sleep: e.g., consistent wind-down start time and no extra bargaining after lights out.
- Respectful tone: e.g., no yelling, shaming, or threats; repair after ruptures.

## Areas Where Individual Styles Are Welcome

- e.g., bedtime book voices/playfulness, meal prep style, outdoor risk tolerance within safe bounds, humor.

{role_section}

{team_section}

{debrief_section}
"""


def cmd_init_cross_household(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers_dir.mkdir(parents=True, exist_ok=True)
    out_path = caregivers_dir / CROSS_HOUSEHOLD_FILENAME
    if out_path.exists() and not args.overwrite:
        print(
            f"ERROR: Cross-household agreements already exist at {out_path}. Pass --overwrite to replace them.",
            file=sys.stderr,
        )
        return 1

    today_str = dt.date.today().isoformat()
    mode, content = render_cross_household_content(args.structure, today_str)
    out_path.write_text(content, encoding="utf-8")

    if args.format == "json":
        print(
            json.dumps(
                {
                    "cross_household_agreements_path": str(out_path),
                    "family_structure": args.structure,
                    "coparenting_mode": mode,
                    "updated_at": today_str,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(f"Initialized cross-household agreements ({args.structure} / {mode}): {out_path}")
    return 0


def cmd_init_household(args: argparse.Namespace) -> int:
    caregivers_dir = Path(args.caregivers_dir).expanduser().resolve()
    caregivers_dir.mkdir(parents=True, exist_ok=True)
    household_id = slugify(args.household)
    household_label = (args.label or household_id.replace("-", " ").title()).strip()
    out_path = caregivers_dir / f"household-{household_id}-agreements.md"
    if out_path.exists() and not args.overwrite:
        print(
            f"ERROR: Household agreements already exist at {out_path}. Pass --overwrite to replace them.",
            file=sys.stderr,
        )
        return 1

    today_str = dt.date.today().isoformat()
    content = render_household_content(household_id, household_label, args.mode, today_str)
    out_path.write_text(content, encoding="utf-8")

    if args.format == "json":
        print(
            json.dumps(
                {
                    "household_agreements_path": str(out_path),
                    "household_id": household_id,
                    "household_label": household_label,
                    "household_mode": args.mode,
                    "updated_at": today_str,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(
            f"Initialized household agreements ({household_label}, {args.mode}): {out_path}"
        )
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
        print(f"Initialized legacy family agreements: {out_path}")
        print(
            "Tip: For blended or two-household families, prefer `init-cross-household` and `init-household`."
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Manage optional caregiver profiles and split household/cross-household agreements."
    )
    parser.add_argument(
        "--caregivers-dir",
        default=str(default_caregivers_dir()),
        help="Directory holding caregiver profile Markdown files (default: <repo>/profiles/caregivers).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="List all stored caregiver profiles and agreement files.")
    p_list.add_argument("--household", help="Optional household_id filter.")
    p_list.add_argument("--format", choices=("text", "json"), default="text")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser(
        "show",
        help="Show the active or named caregiver profile (non-fatal if unconfigured/ambiguous).",
    )
    p_show.add_argument("--caregiver", help="Caregiver slug or name.")
    p_show.add_argument("--household", help="Optional household_id scope filter.")
    p_show.add_argument(
        "--include-agreements",
        action="store_true",
        help="Include cross-household, household, and legacy agreement content when present.",
    )
    p_show.add_argument("--format", choices=("text", "json"), default="text")
    p_show.set_defaults(func=cmd_show)

    p_create = sub.add_parser("create", help="Create a new optional caregiver profile.")
    p_create.add_argument("--name", required=True, help="Caregiver's first name or nickname.")
    p_create.add_argument(
        "--role",
        default="parent",
        help="Role label (e.g., bio-mom, bio-dad, stepmom, stepdad, stepparent, bonus-parent, parent, caregiver).",
    )
    p_create.add_argument("--household", help="Optional household slug (e.g., home-a, home-b).")
    p_create.add_argument(
        "--relationship-stage",
        choices=RELATIONSHIP_STAGES,
        help="Optional stepparent relationship stage (early-bonding, transitioning, established).",
    )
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

    p_cross = sub.add_parser(
        "init-cross-household",
        help="Create cross-household-agreements.md for cooperative or parallel two-household setups.",
    )
    p_cross.add_argument(
        "--structure",
        required=True,
        choices=FAMILY_STRUCTURES,
        help="Family structure scenario.",
    )
    p_cross.add_argument(
        "--overwrite", action="store_true", help="Overwrite existing cross-household-agreements.md."
    )
    p_cross.add_argument("--format", choices=("text", "json"), default="text")
    p_cross.set_defaults(func=cmd_init_cross_household)

    p_hh = sub.add_parser(
        "init-household",
        help="Create household-<slug>-agreements.md for a specific household's private agreements.",
    )
    p_hh.add_argument("--household", required=True, help="Household slug (e.g., home-a, home-b, primary).")
    p_hh.add_argument("--label", help="Human-readable label (e.g., 'Home A', 'Mom & Stepdad Home').")
    p_hh.add_argument(
        "--mode",
        choices=HOUSEHOLD_MODES,
        default="couple",
        help="Household adult configuration (couple, blended-couple, single-parent).",
    )
    p_hh.add_argument(
        "--overwrite", action="store_true", help="Overwrite existing household agreement file."
    )
    p_hh.add_argument("--format", choices=("text", "json"), default="text")
    p_hh.set_defaults(func=cmd_init_household)

    p_agr = sub.add_parser(
        "init-agreements",
        help="Legacy helper to create single-file family-agreements.md (for two-household setups use init-cross-household and init-household).",
    )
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
