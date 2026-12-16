"""Copy the reusable engine into a clean, non-overwriting episode folder."""
import re,sys,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
if len(sys.argv)!=2 or not re.fullmatch('[A-Za-z][A-Za-z0-9_-]{0,55}',sys.argv[1]):
 raise SystemExit('Use python new_story.py night_train')
p=root/sys.argv[1]
p.mkdir()
(p/'film').mkdir()
for name in ['run.py','voice.py','stage.mjs','art.mjs','render.mjs','export.py','board.py','dictionary.json','requirements.txt','package.json','package-lock.json','models.lock','THIRD-PARTY.md']:
 shutil.copy2(root/'Echo'/name,p/name)
for name in ['analysis','extras']:shutil.copytree(root/name,p/name)
print('New engine directory',p)
print('Follow FICTION.md to author film/config.json, the scene module and score.py.')
