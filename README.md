# Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue (Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-creative-fatigue-hook-hold-audit` | **License:** MIT

- **EN:** Diagnoses paid social ad creative fatigue using Hook Rate, Hold Rate, Frequency, and CPM trends to decide when to refresh, iterate, or pause.
- **VI:** **Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo** - Chẩn đoán tình trạng mỏi quảng cáo trên mạng xã hội qua Hook Rate, Hold Rate, tần suất hiển thị và xu hướng CPM để quyết định lúc nào cần làm mới, chỉnh sửa hay tạm dừng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue** (**Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- CPA or ROAS degrades steadily over 2-4 weeks without any changes to landing pages or bids.
- Ad frequency climbs above 2.5-3.5 in prospecting campaigns while CTR declines.
- Creative teams need objective data on whether to replace only the opening hook or scrap the entire ad.

**Sample Prompts (EN / VI):**
- *"Use `gro-creative-fatigue-hook-hold-audit` to execute Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue for my current project."*
- *"Áp dụng skill `gro-creative-fatigue-hook-hold-audit` (Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Creative fatigue shows up in rising frequency and falling CTR/Hook Rate before it destroys ROAS.
- Separate attention failure (Hook Rate), persuasion failure (Hold Rate / CTR), and conversion failure (CVR).
- Replace fatigued winners with fresh variations of the winning angle rather than abandoning proven angles.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Ad-Level Time Series (14-30d)** | Daily or weekly Impressions, Spend, Frequency, CPM, CTR (all & outbound), 3s Video Plays, ThruPlays, and CPA. |
| **Platform & Placement Mix** | Breakdown across Reels/TikTok, Feed, and Stories to spot placement-specific decay. |
| **Active Creative Assets** | Links or IDs to the video/static creatives currently receiving > 10% of spend. |
| **Landing Page Conversion Rate** | Post-click CVR and bounce rate per ad URL to isolate creative fatigue from landing-page decay. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Ad-Level Time Series (14-30d)": "<Daily or weekly Impressions, Spend, Frequency, C>",
  "Platform & Placement Mix": "<Breakdown across Reels/TikTok, Feed, and Stories>",
  "Active Creative Assets": "<Links or IDs to the video/static creatives curre>",
  "Landing Page Conversion Rate": "<Post-click CVR and bounce rate per ad URL to iso>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Compute Diagnostic Creative Metrics
  - Calculate Hook Rate = (3-Second Video Plays / Impressions) x 100% (or 2s views on TikTok).
  - Calculate Hold Rate = (ThruPlays or 15s Views / 3-Second Video Plays) x 100%, and Outbound CTR.

### Step 2: Plot Fatigue Decay Curves
  - Compare Week 1 vs. Week 3+ metrics for Frequency, Outbound CTR, Hook Rate, and CPA on top-spending ads.
  - Flag ads where Frequency > 2.8 (prospecting) or > 6.0 (retargeting) alongside a >= 20% drop in CTR.

### Step 3: Classify Failure Mode per Ad
  - Low Hook Rate (< 25%) + Good Hold Rate: Keep body, film 3-5 new opening hooks/thumbnails.
  - High Hook Rate (>= 30%) + Low Hold Rate (< 25%) or Low CTR: Rewrite the middle script, tighten pacing, or clarify the CTA.

### Step 4: Check Landing Page vs. Ad Mismatch
  - If CTR is strong (>= 1.5%) but CVR drops, audit message match between the ad promise and landing page hero.
  - Verify no broken links, slow mobile load times, or expired promo codes are causing post-click drop-off.

### Step 5: Execute Creative Refresh Queue
  - Queue modular hook swaps for fatigued winners within 5 business days.
  - Rotate fresh static/carousel formats alongside video to unlock different inventory pockets and lower CPM.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Hook Rate (Meta) = 3-Second Video Views / Impressions (Benchmark: >= 25-30%).
- Hold Rate (Meta) = ThruPlays / 3-Second Video Views (Benchmark: >= 25-35%).
- Fatigue Trigger: Prospecting Frequency >= 3.0 AND Outbound CTR drops >= 20% from launch week.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Killing an entire ad concept when only the first 3 seconds needed a visual refresh.
- [!] Using 'CTR (All)' instead of 'Outbound CTR (Link Click-Through Rate)' on Meta, which inflates performance via comments and expands.
- [!] Ignoring static image and carousel ads, which often sustain lower CPMs when video auctions get crowded.

### Verification Checklist
- [ ] Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status.
- [ ] Week-over-week decay chart for top 5 spenders.
- [ ] Actionable creative iteration brief (Hook Swap vs. Body Rewrite vs. Full Retirement).
- [ ] Weekly creative health alert thresholds configured in reporting.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-creative-fatigue-hook-hold-audit.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-creative-fatigue-hook-hold-audit` (Windows) or `~/.gemini/config/plugins/gro-creative-fatigue-hook-hold-audit` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-creative-fatigue-hook-hold-audit/` into `.agents/skills/gro-creative-fatigue-hook-hold-audit` or `.claude/skills/gro-creative-fatigue-hook-hold-audit`.

### Repository Layout / Cấu trúc tệp
```text
gro-creative-fatigue-hook-hold-audit/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-creative-fatigue-hook-hold-audit/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
