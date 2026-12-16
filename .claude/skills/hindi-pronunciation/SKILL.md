---
name: hindi-pronunciation
description: "Use for hindi pronunciation. Listen to the hardest consonant clusters and add tested respellings to dictionary.json."
---
# Hindi Pronunciation

For voice production read VOICE.md. Assign an acting intention to each line. Audition the hook, emotional peak and payoff with voice_lab.py, retake weak phrases and check the mastered audio. Use the selected take cache in the episode folder. Preserve the user's requested language and actor choices.

Input is $ARGUMENTS. For a project operation use its existing basename as KEY. For a new film use the subject and follow CLAUDE.md. Read analysis/production-rules.json and voice.py and dictionary.json first.

1. Identify the affected beat, file or source observation. Preserve the last working version.
2. Listen to the hardest consonant clusters and add tested respellings to dictionary.json. Work directly in the source or project notes and record the evidence.
3. Produce a take choice, timing or pronunciation patch. Compare the dry line to the script and verify no truncated ends. Where applicable run `python run.py preview --project KEY` from the project root after the required stage exists. Do not rerun profile.py outside a disposable reference analysis copy.
4. If this fails, isolate the earliest incorrect input, correct only that stage and replay its dependents using CLAUDE.md. Report any check that could not run.

Example invocation is `/hindi-pronunciation demo`. For a demonstration use the empty glass reveal at beat 12 as a continuity anchor. Hand the result and any changed timings to the production director.
