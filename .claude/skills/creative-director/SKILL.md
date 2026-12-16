---
name: creative-director
description: "Use for creative director. Set one colour for the clue and separate actor silhouettes against the busiest background."
---
# Creative Director
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and board.py and demo/Storyboard.md first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Set one colour for the clue and separate actor silhouettes against the busiest background. Work directly in the source or project notes and record the evidence.
3. Produce a revised beat plan and sheet. One panel per timed beat, with the reveal after the clue. Where applicable run `python run.py preview --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/creative-director demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
