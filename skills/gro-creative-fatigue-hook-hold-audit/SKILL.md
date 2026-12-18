---
name: gro-creative-fatigue-hook-hold-audit
description: >-
  Use when: CPA or ROAS degrades steadily over 2-4 weeks without any changes to landing pages or bids. Diagnoses paid social ad creative fatigue using Hook Rate, Hold Rate, Frequency, and CPM trends to decide when to refresh, iterate, or pause. Produces: Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status. | Kích hoạt khi cần: Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo - Chẩn đoán tình trạng mỏi quảng cáo trên mạng xã hội qua Hook Rate, Hold Rate, tần suất hiển thị và xu hướng CPM để quyết định lúc nào cần làm mới, chỉnh sửa hay tạm dừng..
---

# Auditing Hook Rate, Hold Rate, and Frequency to Fix Creative Fatigue (Kiểm tra Hook Rate, Hold Rate và tần suất để xử lý bão hòa quảng cáo)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-creative-fatigue-hook-hold-audit`
> **VI Summary:** Chẩn đoán tình trạng mỏi quảng cáo trên mạng xã hội qua Hook Rate, Hold Rate, tần suất hiển thị và xu hướng CPM để quyết định lúc nào cần làm mới, chỉnh sửa hay tạm dừng.

## 1. When to Use / Khi nào kích hoạt
- CPA or ROAS degrades steadily over 2-4 weeks without any changes to landing pages or bids.
- Ad frequency climbs above 2.5-3.5 in prospecting campaigns while CTR declines.
- Creative teams need objective data on whether to replace only the opening hook or scrap the entire ad.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Creative fatigue shows up in rising frequency and falling CTR/Hook Rate before it destroys ROAS.
- Separate attention failure (Hook Rate), persuasion failure (Hold Rate / CTR), and conversion failure (CVR).
- Replace fatigued winners with fresh variations of the winning angle rather than abandoning proven angles.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Ad-Level Time Series (14-30d)** | Daily or weekly Impressions, Spend, Frequency, CPM, CTR (all & outbound), 3s Video Plays, ThruPlays, and CPA. |
| **Platform & Placement Mix** | Breakdown across Reels/TikTok, Feed, and Stories to spot placement-specific decay. |
| **Active Creative Assets** | Links or IDs to the video/static creatives currently receiving > 10% of spend. |
| **Landing Page Conversion Rate** | Post-click CVR and bounce rate per ad URL to isolate creative fatigue from landing-page decay. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Hook Rate (Meta) = 3-Second Video Views / Impressions (Benchmark: >= 25-30%).
- Hold Rate (Meta) = ThruPlays / 3-Second Video Views (Benchmark: >= 25-35%).
- Fatigue Trigger: Prospecting Frequency >= 3.0 AND Outbound CTR drops >= 20% from launch week.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Killing an entire ad concept when only the first 3 seconds needed a visual refresh.
- [!] Using 'CTR (All)' instead of 'Outbound CTR (Link Click-Through Rate)' on Meta, which inflates performance via comments and expands.
- [!] Ignoring static image and carousel ads, which often sustain lower CPMs when video auctions get crowded.

### Verification Checklist
- [ ] Ad-level diagnostic table with Hook Rate, Hold Rate, Outbound CTR, Frequency, and Fatigue Status.
- [ ] Week-over-week decay chart for top 5 spenders.
- [ ] Actionable creative iteration brief (Hook Swap vs. Body Rewrite vs. Full Retirement).
- [ ] Weekly creative health alert thresholds configured in reporting.
