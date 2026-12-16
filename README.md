# Hindi animation studio for Claude Code

Open this repository in Claude Code. Start with one of these commands.

    /direct-fiction रात की आखिरी ट्रेन में हर सीट पर मेरा नाम था
    /create-video किसी को अपना नाम भीड़ में कैसे सुनाई देता है?

Claude writes a new plot and scene code for each new topic. The standalone renderer runs authored projects offline after setup. See [fiction direction](FICTION.md) for the expressive horror workflow and [CLAUDE.md](CLAUDE.md) for explainers. Includes 151 project skills.

| Watch | Editable episode | Preview |
|---|---|---|
| [दूसरी आवाज़](films/Doosri-Awaaz.mp4) | [Echo](Echo) • three voices and Praat pitch direction | [25 shots](Echo/film/Preview.jpg) |
| [दस तक गिनना](films/Ten-Hindi-Horror.mp4) | [Ten](Ten) • flashback and mirror reveal | [24 shots](Ten/film/Preview.jpg) |
| [गुलाब शरबत](films/Gulab-Sharbat.mp4) | [Demo](demo) • science story | [21 shots](demo/Preview.jpg) |

## Research and suspense

Use `/direct-fiction` with just a premise. Claude researches the setting and competing plots using its available web tools. [The story workflow](STORY.md) compares ten hooks, shortlists three, tests three endings and checks planted clues before compiling the script into production beats. Scores are editorial judgements. Source quality and plot originality still require review. See [the example brief](stories/relay.json), [preview](stories/relay-preview.jpg) and [film](films/Relay.mp4).

## Expressive Hindi voice
[Listen to 10 emotions](voice-lab/Emotions.mp3) · [Compare the phone scene](voice-lab/Echo-Comparison.mp3) · [Watch the remaster](films/Doosri-Awaaz-Expressive.mp4)

New episodes apply [25 delivery profiles](VOICE.md) with actor-relative pitch, pauses and emphasis. Run `python voice_lab.py voice-lab/audition.json cache/listen` after setup. Original episodes retain their archived voices.

## Voice models
[Download the offline Supertonic 3 pack](https://github.com/Nileshparmar835/new-gpt/releases/download/voice-models-v1/Supertonic-3.zip) or let setup fetch the pinned upstream files. The separate release keeps model weights outside Git history. It includes all four ONNX networks, ten voice styles, the Unicode index, configuration and model licence. The model is subject to [Open RAIL-M](extras/Supertonic-LICENSE), including paragraph 5 and Attachment A.

Extract the pack into this repository so that models/onnx/tts.json exists. Run `python run.py models` to verify all 17 upstream files. Archive SHA-256 is `a3602f002390ba7d279106f1f49fa9e991db3d4154a776458a7255fe1763cb27`.

## Rebuild the latest horror episode

    git clone https://github.com/Nileshparmar835/new-gpt.git
    cd new-gpt
    python run.py setup
    python run.py preview --project Echo
    python run.py render --project Echo
    python run.py check --project Echo

The new export is Echo/film/Film.mp4. Substitute Ten for the other horror short. Original performances and mixes are included. Setup fetches the official voice models and verifies the hashes. No paid voice service or key required. Claude access is separate.

## Story engine
A locally rendered, layered 2.5D film pipeline for Claude Code. Start with CLAUDE.md for direction. See demo/Preview.jpg and demo/Direction.md for a complete story. The reference clips are private and absent from this tree.

## Install
Use a writable folder, Python 3.12, Node 22 or 24 with npm, FFmpeg with libx264 and ffprobe, curl and Noto Sans Devanagari. The tested environment used Linux x64, Node 24 and Python 3.12. Create a virtual environment with python -m venv .venv. Activate .venv/bin/activate on Linux or .venv/Scripts/Activate.ps1 on Windows. On Windows use UTF-8 mode (PYTHONUTF8=1). Allow roughly 3 GB for packages, models and a short render. See THIRD-PARTY.md before downloading models.

```sh
python run.py doctor
python run.py setup
python tests.py
python run.py preview --project demo
python run.py render --project demo --preset high
```

Setup installs pinned direct Python dependencies and npm ci, fetches the official Supertonic 3 revision with resumable curl and checks SHA-256 for every file in models.lock. Models require about 383 MiB, stored in models/. Keep that directory for offline use. Run python run.py models to check or recover files. No key or remote rendering is used. An interrupted download may resume on the next invocation. A failed checksum never becomes the active model. No fallback speech service. Cache hits reuse prior performances. A new inference may differ.

## Using the studio
Open the root in Claude Code. Invoke `/create-video फ्रिज के अंदर ठंड कैसे होती है?`. Claude writes and reviews new scene code, performs research and generates narration text. Its own access terms and network availability are separate. Rendering authored projects works without Claude. The standalone CLI does not invent scenes. For a new topic python run.py create --topic "..." delegates to a locally available Claude CLI with its current permissions. Do not bypass its tool permissions. The three bundled topic strings run directly. With no host, author JSON and MJS according to CLAUDE.md.

```sh
python run.py create --project clock --preset fast
python run.py create --project orbit --preset fast
python run.py resume --project demo
python run.py check --project demo
```

Outputs live in the project folder. Preview rebuilds audio and thumbnails. Render uses existing mix and timeline with current JS. Resume checks the configuration and rebuilds downstream stages. After editing Python voice synthesis settings change the relevant take number. Back up a preferred take before regenerating. Presets fast, cpu, standard, high and cinematic use internal widths 270, 540, 720, 1080 and 1440 with 1080 × 1920 delivery. For landscape set landscape true in the project and recompose for a wide frame, delivered at 1920 × 1080. Default high is native resolution.

## Optional tools
Install Playwright Chromium using python -m playwright install chromium or set CHROME_BIN to a working Chromium binary. Run python monitor.py demo for a screenshot. For interactive playback use python -m http.server 8000 --bind 127.0.0.1 then open http://127.0.0.1:8000/monitor.html?demo and press Play mix. WebGL is a monitor compositor with a GLSL colour pass and Web Audio playback. It falls back to Canvas. Final rendering is CPU based. The rig, perspective camera, textures, glow and contact shadows are procedural. Full volumetric scenes, arbitrary 3D character models, automated Blender passes and physically simulated fluid are outside this implementation.

Reference work is optional. Use a disposable copy for a new corpus. scan.py takes an MP4 directory and writes numbered metrics plus temporary stills under /tmp on Linux. profile.py, enrich.py and the sampled labels are specific to the nine originals, in sorted file order. For optional ASR install faster-whisper==1.2.1 and use a local Systran/faster-whisper-small directory with python transcribe.py MODEL_DIR CLIP_DIR or python align.py demo MODEL_DIR. ASR hypotheses remain separate from the scripted word estimates. Review before making captions. The private analysis package contains the shot index, contact sheets, alignment data and raw diagnostics. Do not publish that archive.

## Release
Inspect git status including hidden .claude/skills. Exclude models, caches, originals and private analysis. Run python tests.py and the two fast renders on a fresh checkout before claiming validation.  See QA.md for limitations.
