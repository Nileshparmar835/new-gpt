---
name: production-timeline
description: "Use for production timeline. Use the audio sample count to set the final frame and ensure no gaps or overlapping beats."
---
# Production Timeline
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and board.py and demo/Storyboard.md first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Use the audio sample count to set the final frame and ensure no gaps or overlapping beats. Work directly in the source or project notes and record the evidence.
3. Produce a revised beat plan and sheet. One panel per timed beat, with the reveal after the clue. Where applicable run `python run.py preview --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/production-timeline demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
