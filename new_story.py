"""Copy the reusable engine into a clean, non-overwriting episode folder."""
import re,sys,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
if len(sys.argv)!=2 or not re.fullmatch('[A-Za-z][A-Za-z0-9_-]{0,55}',sys.argv[1]):
 raise SystemExit('Use python new_story.py night_train')
p=root/sys.argv[1]
p.mkdir()
(p/'film').mkdir()
for name in ['run.py','stage.mjs','art.mjs','render.mjs','export.py','board.py','dictionary.json','requirements.txt','package.json','package-lock.json','models.lock','THIRD-PARTY.md']:
 shutil.copy2(root/'Echo'/name,p/name)
for name in ['analysis','extras']:shutil.copytree(root/name,p/name)
for name in ['voice.py','performance.py']:shutil.copy2(root/name,p/name)
shutil.copy2(root/'stories/score.py',p/'score.py')
shutil.copy2(root/'stories/art.mjs',p/'art.mjs')
board=p/'board.py'
board.write_text(board.read_text().replace('ECHO    •    FRAME PLAN','STORY   •    FRAME PLAN'),encoding='utf8')
stage=p/'stage.mjs'
stage.write_text(stage.read_text().replace('(b.n===14&&u>.32&&u<.55)||(b.n===24&&u<.16)||b.n===23',"b.fx==='thud'&&u<.1"))
print('New engine directory',p)
print('Follow STORY.md to compile the brief, then author the scene module.')
