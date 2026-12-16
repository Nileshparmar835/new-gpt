---
name: create-video
description: "Use for create video. Take the argument as a topic and execute CLAUDE.md through delivery. Author a fresh JSON and scene module for it."
---
# Create Video

For voice production read VOICE.md. Assign an acting intention to each line. Audition the hook, emotional peak and payoff with voice_lab.py, retake weak phrases and check the mastered audio. Use the selected take cache in the episode folder. Preserve the user's requested language and actor choices.


For original fiction, follow STORY.md before any production. Research the setting and similar plots, compare ten openings and three endings, plant two clues, then run story.py on the new brief. Reuse its generated episode config and continue through FICTION.md for video requests. For a standalone writing or research request return only the requested stage.

For fiction or suspense, immediately follow .claude/skills/direct-fiction/SKILL.md and FICTION.md with the requested premise instead of the explainer example below.
Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and CLAUDE.md and run.py first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Take the argument as a topic and execute CLAUDE.md through delivery. Author a fresh JSON and scene module for it. Work directly in the source or project notes and record the evidence.
3. Produce a production checkpoint. A valid project key resolves to the same brief after resume. Where applicable run `python run.py doctor` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/create-video ठंडे गिलास पर पानी क्यों आता है?`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.

Run the full sequence in CLAUDE.md now. The requested output is the actual MP4, preview and production files.
