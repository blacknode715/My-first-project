---
name: yt-edit
description: Convert timestamped transcripts into an edit decision list.
---
# yt-edit

Input: SRT, VTT or Whisper JSON transcript. If timestamps are absent, do not invent them.

Run deadair.py to flag long pauses, filler-only cues and restarted sentences. Treat output as an edit decision list, not an automatic edit. Check every suggested cut against the actual footage, especially silent demonstrations, music, reaction shots and intentional dramatic pauses. Preserve breaths and emotional beats. Report timecodes, reason and estimated duration impact. Never claim the video file was modified.
