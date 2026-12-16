import argparse,json,sys,os,shutil,hashlib,subprocess as sp,platform
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def models():
 for filename,digest in json.load(open('models.lock')).items():
  p=Path(filename);p.parent.mkdir(exist_ok=True,parents=True)
  def good(f):return f.exists() and hashlib.sha256(f.read_bytes()).hexdigest()==digest
  if good(p):continue
  url='https://huggingface.co/Supertone/supertonic-3/resolve/3cadd1ee6394adea1bd021217a0e650ede09a323/'+filename[7:]
  tmp=p.with_suffix('.part')
  for n in range(2):
   if good(tmp):break
   result=sp.run(['curl','-fL','--retry','3','-C','-','-o',tmp,url])
   if good(tmp):break
   if result.returncode in (0,33,22):tmp.unlink(missing_ok=True)
  if not good(tmp):raise RuntimeError('checksum or network failure '+filename)
  tmp.replace(p)
 print('Model hashes verified')
def main():
 pa=argparse.ArgumentParser();pa.add_argument('step',choices=['setup','doctor','preview','render','create','check','resume','models'])
 pa.add_argument('--project',default='demo');pa.add_argument('--topic');pa.add_argument('--preset',default='high')
 a=pa.parse_args()
 if a.step in ['doctor','setup']:
  print(platform.platform(),platform.python_version(),os.cpu_count(),'logical CPUs',shutil.disk_usage('.').free,'free bytes')
  for name in ['node','npm','ffmpeg','ffprobe','curl','blender','chromium','nvidia-smi','claude']:print(name,shutil.which(name))
  if a.step=='doctor':return
  sp.run([sys.executable,'-m','pip','install','-r','requirements.txt'],check=True);sp.run([shutil.which('npm'),'ci'],check=True)
 if a.step in ['setup','models']:models();return
 if a.project in ('Echo','Ten'):
  if a.step in ('create','resume','render'):
   if not (Path(a.project)/'film/Mix.wav').exists():
    sp.run([sys.executable,'run.py','voice'],cwd=a.project,check=True)
   sp.run([sys.executable,'-c',"from export import render,Path;import sys;render(Path('film'),sys.argv[1])",a.preset],cwd=a.project,check=True)
  else:sp.run([sys.executable,'run.py',a.step],cwd=a.project,check=True)
  return
 if a.topic:
  import re
  for f in Path('.').glob('*.json'):
   if f.name in ['demo.json','orbit.json','clock.json'] and json.load(open(f,encoding='utf8')).get('topic')==a.topic:a.project=f.stem;break
  else:
   if not shutil.which('claude'):sys.exit('New topics require the Claude authoring host. Open this folder in Claude Code and invoke /create-video with the topic. Local rendering accepts --project.')
   sp.run(['claude','-p','/create-video '+a.topic],check=True);return
 d=Path(a.project);d.mkdir(exist_ok=True)
 from export import render,qa
 if a.step=='check':qa(d);return
 if a.step=='render':render(d,a.preset);return
 cfg=json.load(open(a.project+'.json',encoding='utf8'))
 fingerprint=hashlib.sha256(json.dumps(cfg).encode()+Path('dictionary.json').read_bytes()).hexdigest()
 def mark(name):(d/'checkpoint.json').write_text(json.dumps(dict(stage=name,hash=fingerprint)))
 ready=a.step=='resume' and (d/'checkpoint.json').exists() and json.load(open(d/'checkpoint.json'))['hash']==fingerprint
 if not ready or not (d/'Hindi.wav').exists():
  models()
  from voice import build
  (d/'config.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2),encoding='utf8')
  build(cfg,d);mark('voice')
 from sound import mix
 from board import board
 mix(d);mark('mix');board(d);mark('preview')
 if a.step!='preview':render(d,a.preset);mark('export')
if __name__=='__main__':main()
