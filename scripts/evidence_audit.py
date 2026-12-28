#!/usr/bin/env python3
"""Audit knowledge-base verification freshness and lint for superseded/pop-science claims."""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


BLOCKLIST_PATTERNS: List[Tuple[str, str, str]] = [
    (
        "erikson_stage_citation",
        r"\(erikson\)",
        "Replace Erikson stage citations with empirical EF, self-regulation, self-efficacy, or SDT benchmarks.",
    ),
    (
        "whole_brain_child",
        r"the whole-brain child",
        "Remove trade-book citation as primary scientific evidence; cite peer-reviewed attachment/arousal reviews instead.",
    ),
    (
        "learned_helplessness",
        r"learned helplessness",
        "Avoid pre-2016 learned helplessness framing for everyday over-helping; describe undermining self-efficacy or skill practice.",
    ),
    (
        "jade_jargon",
        r"\bjade-ing\b",
        "Replace unlabeled 'JADE-ing' jargon with 'debate & over-explaining loops'.",
    ),
    (
        "mid_20s_myth",
        r"lasting into the mid-20s",
        "Avoid fixed age-25 cutoff wording; describe ongoing executive-control refinement into adulthood with no fixed cutoff.",
    ),
    (
        "dual_systems_remodeling",
        r"dual-systems remodeling",
        "Replace unqualified dual-systems framing with contemporary social-affective sensitivity and experience-dependent plasticity wording.",
    ),
    (
        "pfc_offline",
        r"prefrontal cortex is temporarily offline",
        "Replace literal on/off phrasing with acute high arousal impairing executive control and working memory.",
    ),
    (
        "amygdala_blocks",
        r"dysregulated amygdala blocks access",
        "Replace simplified brain-region blocking phrasing with acute stress arousal impairing executive control and working memory.",
    ),
    (
        "timeout_abandonment",
        r"links distress with abandonment",
        "Distinguish harsh/shaming/prolonged isolation during distress from calm, brief, predictable cool-down breaks for willful noncompliance.",
    ),
    (
        "one_week_micro_habit",
        r"1-week micro-habit",
        "Use '1-week micro-practice experiment' (habit automaticity typically takes 6–10+ weeks per Singh et al., 2024).",
    ),
    (
        "pas_diagnosis",
        r"parental alienation syndrome",
        "Avoid unrecognized alienation-syndrome diagnosis labels; describe observable behaviors (badmouthing, interfering with handoffs, loyalty binds).",
    ),
    (
        "narcissistic_ex_label",
        r"\bnarcissistic ex\b",
        "Avoid armchair personality-disorder labels for another adult; describe specific observable behaviors neutrally.",
    ),
    (
        "day_one_stepparent_discipline",
        r"equal disciplinarian from day 1",
        "Use affinity-before-authority framing: biological parent leads primary discipline early while the stepparent builds trust and backs agreed rules.",
    ),
]


def default_repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def parse_scalar(raw: str) -> Any:
    value = raw.strip()
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    if re.fullmatch(r"\d+", value):
        return int(value)
    return value


def split_frontmatter(text: str) -> Tuple[Optional[Dict[str, Any]], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text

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


def add_months(base_date: dt.date, months: int) -> dt.date:
    total = (base_date.year * 12 + (base_date.month - 1)) + months
    year, month0 = divmod(total, 12)
    month = month0 + 1
    last_day = calendar.monthrange(year, month)[1]
    day = min(base_date.day, last_day)
    return dt.date(year, month, day)


def parse_iso_date(value: Any) -> dt.date:
    if not isinstance(value, str):
        raise ValueError(f"Expected ISO date string YYYY-MM-DD, got {value!r}.")
    return dt.date.fromisoformat(value.strip())


def inspect_verified_file(path: Path, display_name: str, today: dt.date) -> Dict[str, Any]:
    meta, _ = split_frontmatter(path.read_text(encoding="utf-8"))
    if not meta or "last_verified" not in meta:
        return {
            "file": display_name,
            "path": str(path),
            "last_verified": None,
            "review_interval_months": None,
            "due_date": None,
            "days_until_due": None,
            "status": "missing_metadata",
        }

    try:
        verified_date = parse_iso_date(meta.get("last_verified"))
    except ValueError:
        return {
            "file": display_name,
            "path": str(path),
            "last_verified": str(meta.get("last_verified")),
            "review_interval_months": None,
            "due_date": None,
            "days_until_due": None,
            "status": "missing_metadata",
        }

    raw_interval = meta.get("review_interval_months", 12)
    try:
        interval = int(raw_interval)
        if interval <= 0:
            raise ValueError("interval must be positive")
    except (TypeError, ValueError):
        interval = 12

    due_date = add_months(verified_date, interval)
    days_until_due = (due_date - today).days

    if days_until_due < 0:
        status = "overdue"
    elif days_until_due <= 30:
        status = "due_soon"
    else:
        status = "current"

    return {
        "file": display_name,
        "path": str(path),
        "last_verified": verified_date.isoformat(),
        "review_interval_months": interval,
        "due_date": due_date.isoformat(),
        "days_until_due": days_until_due,
        "status": status,
    }


def inspect_knowledge_file(path: Path, knowledge_dir: Path, today: dt.date) -> Dict[str, Any]:
    return inspect_verified_file(path, path.relative_to(knowledge_dir).as_posix(), today)


def cmd_check(args: argparse.Namespace) -> int:
    knowledge_dir = Path(args.knowledge_dir).expanduser().resolve()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    model_guide_path = (
        Path(args.model_guide).expanduser().resolve()
        if args.model_guide
        else (knowledge_dir.parent / "LLM-Model-Recommendations.md").resolve()
    )

    if args.only_model_guide:
        if not model_guide_path.is_file():
            print(f"ERROR: Model recommendations guide not found: {model_guide_path}", file=sys.stderr)
            return 1
        results = [inspect_verified_file(model_guide_path, model_guide_path.name, today)]
        header = f"LLM model recommendations freshness check (as of {today.isoformat()})"
    else:
        if not knowledge_dir.is_dir():
            print(f"ERROR: Knowledge directory not found: {knowledge_dir}", file=sys.stderr)
            return 1

        files = sorted(
            p for p in knowledge_dir.rglob("*.md") if not p.name.startswith("_")
        )
        results = [inspect_knowledge_file(p, knowledge_dir, today) for p in files]
        if not args.no_model_guide and model_guide_path.is_file():
            results.append(inspect_verified_file(model_guide_path, model_guide_path.name, today))
        header = f"Knowledge-base & model-guide freshness check (as of {today.isoformat()})"

    counts = {
        "total": len(results),
        "current": sum(1 for r in results if r["status"] == "current"),
        "due_soon": sum(1 for r in results if r["status"] == "due_soon"),
        "overdue": sum(1 for r in results if r["status"] == "overdue"),
        "missing_metadata": sum(1 for r in results if r["status"] == "missing_metadata"),
    }
    has_issues = counts["overdue"] > 0 or counts["missing_metadata"] > 0

    if args.format == "json":
        print(
            json.dumps(
                {
                    "today": today.isoformat(),
                    "knowledge_dir": str(knowledge_dir),
                    "counts": counts,
                    "files": results,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(header)
        for r in results:
            if r["status"] == "missing_metadata":
                print(f"  [MISSING]  {r['file']} — missing/invalid last_verified frontmatter")
            else:
                tag = {
                    "current": "CURRENT",
                    "due_soon": "DUE SOON",
                    "overdue": "OVERDUE",
                }[r["status"]]
                days = r["days_until_due"]
                timing = (
                    f"{abs(days)}d overdue"
                    if days < 0
                    else f"due in {days}d"
                )
                print(
                    f"  [{tag:<8}] {r['file']} — verified {r['last_verified']} "
                    f"(next review {r['due_date']}, {timing})"
                )
        print(
            f"\nSummary: {counts['total']} files | "
            f"{counts['current']} current | {counts['due_soon']} due_soon | "
            f"{counts['overdue']} overdue | {counts['missing_metadata']} missing_metadata"
        )

    if has_issues and not args.warn_only:
        return 1
    return 0


def collect_lint_targets(repo_root: Path) -> List[Path]:
    excluded = {
        (repo_root / "knowledge" / "evidence-standards.md").resolve(),
        (repo_root / "scripts" / "evidence_audit.py").resolve(),
    }
    targets: List[Path] = []
    scan_specs = [
        (repo_root / "knowledge", "*.md"),
        (repo_root / ".agents", "*.md"),
        (repo_root / ".codex", "*.toml"),
        (repo_root / ".opencode", "*.md"),
        (repo_root / ".claude", "*.md"),
    ]
    for base, pattern in scan_specs:
        if not base.is_dir():
            continue
        for path in sorted(base.rglob(pattern)):
            if path.resolve() in excluded:
                continue
            targets.append(path)
    for root_file in ("LLM-Model-Recommendations.md", "CLAUDE.md"):
        candidate = repo_root / root_file
        if candidate.is_file() and candidate.resolve() not in excluded:
            targets.append(candidate)
    return targets


def cmd_lint(args: argparse.Namespace) -> int:
    repo_root = Path(args.repo_root).expanduser().resolve()
    targets = collect_lint_targets(repo_root)
    compiled = [
        (rule_id, re.compile(pattern, re.IGNORECASE), hint)
        for rule_id, pattern, hint in BLOCKLIST_PATTERNS
    ]

    findings: List[Dict[str, Any]] = []
    for path in targets:
        rel = path.relative_to(repo_root).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        for line_no, line in enumerate(lines, start=1):
            for rule_id, regex, hint in compiled:
                for match in regex.finditer(line):
                    findings.append(
                        {
                            "file": rel,
                            "line": line_no,
                            "rule": rule_id,
                            "match": match.group(0),
                            "hint": hint,
                        }
                    )

    if args.format == "json":
        print(
            json.dumps(
                {
                    "repo_root": str(repo_root),
                    "files_scanned": len(targets),
                    "violation_count": len(findings),
                    "violations": findings,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
    else:
        print(f"Scientific blocklist lint ({len(targets)} files scanned)")
        if not findings:
            print("  PASS: 0 blocklist violations found.")
        else:
            for item in findings:
                print(
                    f"  [VIOLATION] {item['file']}:{item['line']} "
                    f"({item['rule']}) matched {item['match']!r} — {item['hint']}"
                )
            print(f"\nSummary: {len(findings)} violation(s) found.")

    if findings and not args.warn_only:
        return 1
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit knowledge-base verification dates and lint for superseded/pop-science phrases."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser(
        "check",
        help="Check last_verified freshness across knowledge/**/*.md and LLM-Model-Recommendations.md.",
    )
    p_check.add_argument(
        "--knowledge-dir",
        default=str(default_repo_root() / "knowledge"),
        help="Path to the knowledge directory (default: <repo>/knowledge).",
    )
    p_check.add_argument(
        "--model-guide",
        help="Path to LLM-Model-Recommendations.md (default: <knowledge_dir>/../LLM-Model-Recommendations.md).",
    )
    p_check.add_argument(
        "--no-model-guide",
        action="store_true",
        help="Skip checking LLM-Model-Recommendations.md.",
    )
    p_check.add_argument(
        "--only-model-guide",
        action="store_true",
        help="Check only LLM-Model-Recommendations.md freshness.",
    )
    p_check.add_argument(
        "--today",
        help="Override reference date (YYYY-MM-DD) for testing or scheduled audits.",
    )
    p_check.add_argument("--format", choices=("text", "json"), default="text")
    p_check.add_argument(
        "--warn-only",
        action="store_true",
        help="Exit 0 even when overdue or missing-metadata files are found.",
    )
    p_check.set_defaults(func=cmd_check)

    p_lint = sub.add_parser(
        "lint",
        help="Scan knowledge/, .agents/, .codex/, .opencode/, .claude/, and CLAUDE.md for blocklisted superseded phrases.",
    )
    p_lint.add_argument(
        "--repo-root",
        default=str(default_repo_root()),
        help="Repository root directory (default: parent of scripts/).",
    )
    p_lint.add_argument("--format", choices=("text", "json"), default="text")
    p_lint.add_argument(
        "--warn-only",
        action="store_true",
        help="Exit 0 even when violations are found.",
    )
    p_lint.set_defaults(func=cmd_lint)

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
