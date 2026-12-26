# Creator Operations Toolkit: Kaladarpon + Unseen Chronicles

This repository contains 11 YouTube workflow skill guides and 6 dependency-free Python utilities, adapted from the MIT-licensed upstream project [chatgpt-youtube-agent-skill](https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill).

## Two separate brands

- **YouTube:** কালদর্পণ (Chronicle). Editorial identity: History, Mystery, Story & Knowledge. English-first global storytelling; cinematic documentary and Shorts.
- **Facebook:** Unseen Chronicles. Separate page identity and publishing workflow. Global English content across dark history, mysteries, true crime, science and technology.

Never mix the brand names, platform-specific metadata, profile voice or calls to action. Shared research and production standards are allowed.

## Mandatory story structure

Every video follows **Hook → Curiosity → Conflict → Reveal → Payoff**. Open with a concrete, high-stakes question or surprising verifiable claim. Confirm the title promise immediately, create an unresolved question, introduce the obstacle or competing explanation, reveal evidence in stages, then explicitly deliver the promised answer. No channel intro or subscribe pitch before the story earns attention. Build a new hook for every Short; do not reuse a generic template.

## The 11 workflows

`yt-script`, `yt-package`, `yt-edit`, `yt-comment`, `yt-plan`, `yt-viral`, `yt-retention`, `yt-shorts`, `yt-seo`, `yt-chapters`, `yt-audit`.

## The 6 Python tools

- `skills/yt-script/hookscore.py`
- `skills/yt-package/title.py`
- `skills/yt-edit/deadair.py`
- `skills/yt-chapters/chapters.py`
- `skills/yt-retention/retention.py`
- `skills/yt-viral/swipe.py`

Python standard library only. No API keys or third-party packages required. These utilities analyse local text/CSV/JSON inputs; they do not edit video files, access private YouTube accounts, or publish content.

## How to use in ChatGPT

This repository is a source-of-truth workspace, not a native ChatGPT mobile skill installer. In a conversation with repository access, ask ChatGPT to read `PROJECT_GUIDE.md`, the relevant brand profile under `brands/`, and the requested `skills/<skill-name>/SKILL.md`. For Python utilities, provide the input file and ask for the command/output or run them in a Python environment. The repository itself does not execute code.

## Accuracy and limitations

Never invent dates, statistics, quotes, sources, motives or causal explanations. Research claims before scripting and keep a source ledger. Distinguish confirmed fact, disputed interpretation and speculation. Hook scores are heuristic diagnostics, not predictions of views or retention. The swipe utility needs at least four collected videos per channel; its formula classification describes title wording, not why a video performed well. Retention analysis requires an exported CSV; edit and chapter analysis require timestamped transcripts.

## Publishing gate

All scripts, titles, descriptions, thumbnails, comments and edit lists are drafts. Nothing is published automatically. The owner reviews and approves every final output.

## Upstream

Original project and attribution: https://github.com/Jakeschincariol/chatgpt-youtube-agent-skill. MIT license retained.
