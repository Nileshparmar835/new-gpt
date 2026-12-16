---
name: foley-generator
description: "Use for foley generator. Shape filtered noise into a cloth rub or footfall and vary gain between contacts."
---
# Foley Generator
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and sound.py and KEY/timeline.json first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Shape filtered noise into a cloth rub or footfall and vary gain between contacts. Work directly in the source or project notes and record the evidence.
3. Produce a mix or cue correction. Listen at low level and measure decoded peaks after encoding. Where applicable run `python run.py preview --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/foley-generator demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
