---
name: project-documentation
description: "Use for project documentation. Document actual commands and identify optional host dependencies separately from local rendering."
---
# Project Documentation
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and README.md, .gitignore and models.lock first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Document actual commands and identify optional host dependencies separately from local rendering. Work directly in the source or project notes and record the evidence.
3. Produce a verification log with file inventory. Do not include private inputs, secrets or unverified success claims. Where applicable run `python run.py doctor` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/project-documentation demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
