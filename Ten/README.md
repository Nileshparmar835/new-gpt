# दस तक गिनना • Ten
Hindi supernatural short. The same red scarf and diagonal scar identify the man at the door and the final reflection. The last fraction of a second goes dark by design and the counting restarts. The brief light flash at the mirror and synthetic scream are intentional.

## Rebuild the delivered episode
Use Python 3.12, Node 24 with npm and FFmpeg with ffprobe, libx264 and AAC. Install the direct Python dependencies with python -m pip install -r requirements.txt and JavaScript dependencies with npm ci. Run python run.py preview followed by python run.py render. The packaged dry performance and final mix keep timing stable. The local CPU render uses the Three.js perspective camera with procedural vector artwork in ten.mjs. A complete render writes film/Film.mp4 plus QA.json and Review.jpg.

## Make changes
- Adjust framing, wardrobe geometry, expression and lighting in ten.mjs. Stage coordinates refer to 540 × 960 at unit zoom.
- Edit score.py to change the procedural score and effects, then python run.py score. This also updates the preview.
- For new dialogue, read extras/Supertonic-LICENSE and run python run.py setup once to download the pinned models. Change film/config.json and run python run.py voice. This replaces the audio, timing and preview. Run python run.py render afterwards. M2 narrates, F2 plays the mother and F4 plays the child. Some lines are resampled for dramatic delivery. Word timing estimates use text lengths. Lip movement follows audio amplitude.
- Recheck the closing whisper if changing the counting line. The story, shots and music cues are designed together for 24 beats. Synthesis can vary between runs. Archive the original first.
- The animation is stylized 2.5D. The background score, effects and voices are synthetic. No original reference footage appears in the film.
