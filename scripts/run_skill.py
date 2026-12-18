#!/usr/bin/env python3
"""Python runner and input validator for gro-creative-fatigue-hook-hold-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "332",
  "slug": "gro-creative-fatigue-hook-hold-audit",
  "title": "Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue",
  "description": "Diagnoses paid social ad creative fatigue using Hook Rate, Hold Rate, Frequency, and CPM trends to decide when to refresh, iterate, or pause.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Ad-Level Time Series (14-30d)",
      "detail": "Daily or weekly Impressions, Spend, Frequency, CPM, CTR (all & outbound), 3s Video Plays, ThruPlays, and CPA."
    },
    {
      "field": "Platform & Placement Mix",
      "detail": "Breakdown across Reels/TikTok, Feed, and Stories to spot placement-specific decay."
    },
    {
      "field": "Active Creative Assets",
      "detail": "Links or IDs to the video/static creatives currently receiving > 10% of spend."
    },
    {
      "field": "Landing Page Conversion Rate",
      "detail": "Post-click CVR and bounce rate per ad URL to isolate creative fatigue from landing-page decay."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Compute Diagnostic Creative Metrics",
      "actions": [
        "Calculate Hook Rate = (3-Second Video Plays / Impressions) x 100% (or 2s views on TikTok).",
        "Calculate Hold Rate = (ThruPlays or 15s Views / 3-Second Video Plays) x 100%, and Outbound CTR."
      ]
    },
    {
      "stepTitle": "Plot Fatigue Decay Curves",
      "actions": [
        "Compare Week 1 vs. Week 3+ metrics for Frequency, Outbound CTR, Hook Rate, and CPA on top-spending ads.",
        "Flag ads where Frequency > 2.8 (prospecting) or > 6.0 (retargeting) alongside a >= 20% drop in CTR."
      ]
    },
    {
      "stepTitle": "Classify Failure Mode per Ad",
      "actions": [
        "Low Hook Rate (< 25%) + Good Hold Rate: Keep body, film 3-5 new opening hooks/thumbnails.",
        "High Hook Rate (>= 30%) + Low Hold Rate (< 25%) or Low CTR: Rewrite the middle script, tighten pacing, or clarify the CTA."
      ]
    },
    {
      "stepTitle": "Check Landing Page vs. Ad Mismatch",
      "actions": [
        "If CTR is strong (>= 1.5%) but CVR drops, audit message match between the ad promise and landing page hero.",
        "Verify no broken links, slow mobile load times, or expired promo codes are causing post-click drop-off."
      ]
    },
    {
      "stepTitle": "Execute Creative Refresh Queue",
      "actions": [
        "Queue modular hook swaps for fatigued winners within 5 business days.",
        "Rotate fresh static/carousel formats alongside video to unlock different inventory pockets and lower CPM."
      ]
    }
  ],
  "rules": [
    "Hook Rate (Meta) = 3-Second Video Views / Impressions (Benchmark: >= 25-30%).",
    "Hold Rate (Meta) = ThruPlays / 3-Second Video Views (Benchmark: >= 25-35%).",
    "Fatigue Trigger: Prospecting Frequency >= 3.0 AND Outbound CTR drops >= 20% from launch week."
  ],
  "pitfalls": [
    "Killing an entire ad concept when only the first 3 seconds needed a visual refresh.",
    "Using 'CTR (All)' instead of 'Outbound CTR (Link Click-Through Rate)' on Meta, which inflates performance via comments and expands.",
    "Ignoring static image and carousel ads, which often sustain lower CPMs when video auctions get crowded."
  ],
  "checklist": [
    "Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status.",
    "Week-over-week decay chart for top 5 spenders.",
    "Actionable creative iteration brief (Hook Swap vs. Body Rewrite vs. Full Retirement).",
    "Weekly creative health alert thresholds configured in reporting."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
