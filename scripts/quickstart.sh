#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="332"
SKILL_SLUG="gro-creative-fatigue-hook-hold-audit"
REPO_URL="https://github.com/vbc-official/gro-creative-fatigue-hook-hold-audit.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Ad-Level Time Series (14-30d)" "Daily or weekly Impressions, Spend, Frequency, CPM, CTR (all & outbound), 3s Video Plays, ThruPlays, and CPA."
  printf '  - %s: %s\n' "Platform & Placement Mix" "Breakdown across Reels/TikTok, Feed, and Stories to spot placement-specific decay."
  printf '  - %s: %s\n' "Active Creative Assets" "Links or IDs to the video/static creatives currently receiving > 10% of spend."
  printf '  - %s: %s\n' "Landing Page Conversion Rate" "Post-click CVR and bounce rate per ad URL to isolate creative fatigue from landing-page decay."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status."
  printf '%s\n' "2. [ ] Week-over-week decay chart for top 5 spenders."
  printf '%s\n' "3. [ ] Actionable creative iteration brief (Hook Swap vs. Body Rewrite vs. Full Retirement)."
  printf '%s\n' "4. [ ] Weekly creative health alert thresholds configured in reporting."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
