"""Use the new performer without touching the original Echo episode."""
import shutil
import subprocess as sp
import sys
from pathlib import Path

root=Path(__file__).resolve().parents[1]
folder=root/'EchoRemix'
sp.run([sys.executable,'new_story.py',folder.name],cwd=root,check=True)
for name in ('stage.mjs','art.mjs','echo.mjs'):
    shutil.copy2(root/'Echo'/name,folder/name)
shutil.copy2(root/'voice-lab/echo-score.py',folder/'score.py')
shutil.copy2(root/'voice-lab/echo.json',folder/'film/config.json')
sp.run([sys.executable,'run.py','voice'],cwd=folder,check=True)
print('Review EchoRemix/film/Performance.wav and EchoRemix/film/Preview.jpg before rendering.')
