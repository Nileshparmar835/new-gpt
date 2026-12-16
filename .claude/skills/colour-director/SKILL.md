---
name: colour-director
description: "Use for colour director. Sample the hero colour against background luminance and adjust its local contrast."
---
# Colour Director
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and stage.mjs, monitor.html and export.py first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Sample the hero colour against background luminance and adjust its local contrast. Work directly in the source or project notes and record the evidence.
3. Produce a look test or renderer change. Compare one identical timestamp before and after the adjustment. Where applicable run `python run.py render --project KEY --preset cpu` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/colour-director demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
