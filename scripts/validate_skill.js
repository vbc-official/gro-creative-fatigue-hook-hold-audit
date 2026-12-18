#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
