# Start here

For voice production read VOICE.md. Assign an acting intention to each line. Audition the hook, emotional peak and payoff with voice_lab.py, retake weak phrases and check the mastered audio. Use the selected take cache in the episode folder. Preserve the user's requested language and actor choices.


For original fiction, follow STORY.md before any production. Research the setting and similar plots, compare ten openings and three endings, plant two clues, then run story.py on the new brief. Reuse its generated episode config and continue through FICTION.md for video requests. For a standalone writing or research request return only the requested stage.

For original fiction, horror, mystery, suspense, or a request like the Echo and Ten episodes, read FICTION.md and .claude/skills/direct-fiction/SKILL.md and follow their production path. Use ordinary Hindi by default. Keep the single-narrator path below for educational films. The three released examples are in films/. Never overwrite them. Use the actual render tools and report any missing dependency.
 
# Streetlight • production controller
Treat /create-video arguments as the subject and explicit style requests. Use conversational Hindi by default. Work in the repository root. Execute the following sequence without waiting at preview unless requested. Never post publicly or push until the user supplies the destination and asks. All creative planning and scene authorship happen in Claude. Python and Node execute the authored files locally.

## Authoring contract
Read README.md, analysis/visual-style-guide.md and analysis/production-rules.json. Use .claude/skills as a library of procedures. Open only the relevant ones at each phase. Run python run.py doctor and python run.py setup on first use. If Hugging Face is inaccessible, download the official project release archive linked in README.md, verify its SHA-256, extract it at the repository root and rerun setup. For a new subject choose an unused ASCII basename KEY. Never overwrite an unrelated project. Do not invoke --topic from inside Claude. Copy the structure of demo.json and bazaar.mjs into KEY.json and KEY.mjs, then replace the contents with an original story, actors, camera plan and setting specific to this question. See orbit.mjs and clock.mjs for minimal alternatives. No network calls in scene modules. Do not silently recycle the drink scene.

Research primary sources for factual claims, retain links with claim and caveat in KEY/Direction.md. Mark imagined events in production notes. Write ten spoken hooks, score each across the ten dimensions in demo/Direction.md, recompute sums, shortlist three and justify one. Pair each line with visible evidence or a reaction. Write in spoken Devanagari, expand numbers and run pronunciation tests. Assign one voice style M1–M5 or F1–F5 and use restrained speed changes. Give a genuine setup, test, reveal and return to the starting question. Support original fictional plots with a fair clue. Keep the first line under three seconds if practical.

JSON keys are topic, module (KEY), voice and beats. Each beat array is [spoken line, intention, speed, following pause ms, scene identifier, sound]. Sound accepts clink, swish, drop, pour and pluck. Add a new timed synthesis function in sound.py for new noises. Optional take maps zero-based line indices as strings to retake numbers. Voice first using python voice.py KEY.json KEY after creating KEY/. Inspect Hindi.wav, timeline.json and timing. Retake difficult sentences. Never claim forced alignment from weighted word estimates.

Export shots (array of objects with camera, action, face) and world({a,c,t,b,u,q,amp,layer,shot}). One shot per beat. t is seconds, b the timeline beat, u linear fraction, q eased, amp speech envelope. The camera tuple is [x,y,zoom,deltaX,deltaY,deltaZoom] in a 540 by 960 design frame. Paint back to front using layer(z,()=>{...}) with z less than 1000 divided by maximum zoom. art.mjs provides drawing helpers. Keep randomness deterministic, animate joints and pupils before hands, verify contact and occlusion. Choose framing, shadows and gesture from intent. Draw additional geometry for the actual topic. Every beat needs meaningful motion. Avoid captions unless a diagram demands a label.

Run python run.py preview --project KEY. Inspect KEY/Preview.jpg and at least the contact frames. Show the user the chosen line, Hindi.md, Direction.md, Storyboard.md and Preview.jpg. Continue after review. Fix the source of each flaw then rerun preview when a beat or scene changes. Render with python run.py render --project KEY. Watch the export, listen, inspect QA.json and Review.jpg, and report remaining limits. Use python run.py resume --project KEY after interruption. Keep each production self-contained. Never state that publication or a quality target succeeded without evidence.

## Required sequence
1) Read the reference style profile.
2) Read permanent production rules.
3) Detect system capabilities.
4) Check dependencies.
5) Verify voice models.
6) Automatically install missing permitted dependencies.
7) Understand the requested topic.
8) Research factual details.
9) Generate hooks.
10) Select the strongest hook.
11) Write conversational Hindi narration.
12) Review and improve the script.
13) Generate expressive Supertonic narration.
14) Create a synchronized timeline.
15) Design original characters.
16) Generate environments and props.
17) Plan cinematic shots.
18) Create the storyboard.
19) Render the preview sheet.
20) Review visual quality.
21) Repair weak scenes.
22) Animate all scenes.
23) Generate sound effects.
24) Add background music.
25) Synchronize everything.
26) Render the video.
27) Inspect rendered frames.
28) Review the complete video.
29) Repair detected problems.
30) Export the final video.
31) Deliver the final files.
