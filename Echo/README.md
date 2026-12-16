# दूसरी आवाज़  /  Doosri Awaaz
An original Hindi horror short for vertical screens, set in Aman's bedroom and the adjoining room. Echo-Preview.jpg contains the reveal. The performance uses three preset voices, with no voice cloning. The same take is deliberately reused when the imitation succeeds.

## Listen or edit
- film/Hindi.md and film/Storyboard.md hold the script and panels. The source of truth for text and performance is film/config.json.
- Hindi.wav is the unprocessed narration assembly. Performance.wav includes the directed pitch contours, dynamic changes and phone filters. Score.wav contains tension music and ambience, Foley.wav contains impacts, breath, knocks and reflections. Mix.wav is the mastered soundtrack.
- The timing of every shot follows the measured WAV samples. Word boundaries are estimated. Dialogue mouth opening follows speech energy. The final dark hold is intentional.
- The film is layered vector animation using Three.js perspective projection with a CPU canvas renderer. Scene geometry and acting are in echo.mjs. Tiny camera impulses and a soft vignette live in stage.mjs.

## Local reproduction
Use Node 22 or 24, Python 3.12 in a virtual environment, Noto Sans Devanagari, curl and FFmpeg including ffprobe and libx264. Enable UTF-8 on Windows. Run npm ci and python -m pip install -r requirements.txt. Use python run.py preview, then python run.py render. This uses the saved performance. Look in film/Film.mp4 and film/QA.json. The film is encoded at 1080 by 1920 and 30 fps.
 
To change a cue, edit score.py and run python run.py score. After that process finishes, run python run.py render. To change spoken text read extras/Supertonic-LICENSE and run python run.py setup to fetch and verify models. Then change film/config.json, run python run.py voice and render again. Synthesis can vary. Back up the existing WAV files first. Shot count, contour tables and cue indices are coordinated across 25 beats. Recheck their mapping for any structural edits. Do not rewrite the mix during encoding.

Additional dependency for voice performance is praat-parselmouth 0.4.7 (GPL, installed separately). All artwork and sound design were generated locally for this story. The story is fictional.
