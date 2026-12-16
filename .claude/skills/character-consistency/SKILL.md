---
name: character-consistency
description: "Use for character consistency. Centralize costume and skin swatches and compare first and last appearance side by side."
---
# Character Consistency
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and art.mjs person() and bazaar.mjs first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Centralize costume and skin swatches and compare first and last appearance side by side. Work directly in the source or project notes and record the evidence.
3. Produce a rig or pose correction. Review head, hand and eye position at anticipation, contact and release. Where applicable run `node render.mjs KEY preview 540` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/character-consistency demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
