---
name: subtitle-generator
description: "Use for subtitle generator. Build SRT intervals from timeline word bounds in short groups and validate increasing times."
---
# Subtitle Generator
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and board.py, render.mjs and export.py first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Build SRT intervals from timeline word bounds in short groups and validate increasing times. Work directly in the source or project notes and record the evidence.
3. Produce a delivery file or edit decision. Check the first and last frame, audio tail and exported format. Where applicable run `python run.py check --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/subtitle-generator demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
