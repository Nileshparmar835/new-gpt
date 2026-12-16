---
name: technical-validation
description: "Use for technical validation. Verify frame count, dimensions, pixel format and true peak against the output contract."
---
# Technical Validation
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and export.py and KEY/QA.json first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Verify frame count, dimensions, pixel format and true peak against the output contract. Work directly in the source or project notes and record the evidence.
3. Produce a timecoded review and repair record. Record a before and after observation for each correction. Where applicable run `python run.py check --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/technical-validation demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
