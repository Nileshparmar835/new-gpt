---
name: education-writer
description: "Use for education writer. Show a concrete experiment before naming the process and explain one variable at a time."
---
# Education Writer
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and demo/Direction.md and demo.json first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Show a concrete experiment before naming the process and explain one variable at a time. Work directly in the source or project notes and record the evidence.
3. Produce a updated script or annotated decision. Every factual claim has a source and each line has a drawable event. Where applicable run `python run.py preview --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/education-writer demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
