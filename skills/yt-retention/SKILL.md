---
name: yt-retention
description: Diagnose audience-retention exports and prioritise one fix.
---
# yt-retention

Input: YouTube Studio audience-retention CSV and optional timestamped transcript. State if data is missing or too sparse. Run retention.py when available.

Separate opening hook loss, sharp cliffs and gradual mid-video decline. Align sharp drops with transcript only when timestamps are reliable. Recommend the single most consequential change first. Do not assume one universal healthy threshold; compare with video length, format and the channel's own baseline. Retention is diagnostic, not causal proof.
