---
name: style-extractor
description: "Use for style extractor. Distil repeated staging choices from at least three clips into editable production-rules.json fields."
---
# Style Extractor
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and scan.py, profile.py and analysis/reference-report.md first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Distil repeated staging choices from at least three clips into editable production-rules.json fields. Work directly in the source or project notes and record the evidence.
3. Produce a measurement with frame bounds. Separate measured values from interpretation and preserve source order. Where applicable run `python profile.py` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/style-extractor demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
