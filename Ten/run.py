import argparse,json,sys,os,shutil,hashlib,subprocess as sp,platform
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def models():
 for filename,digest in json.load(open('models.lock')).items():
  p=(Path("..") if Path("../models.lock").exists() else Path("."))/filename;p.parent.mkdir(exist_ok=True,parents=True)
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
if __name__=='__main__':
 step=sys.argv[1] if len(sys.argv)>1 else 'render'
 if step=='setup':
  sp.run([sys.executable,'-m','pip','install','-r','requirements.txt'],check=True)
  sp.run([shutil.which('npm'),'ci'],check=True)
  models()
 elif step=='models':models()
 elif step=='voice':
  models()
  from voice import build
  build(json.load(open('film/config.json',encoding='utf8')),Path('film'))
  import score
 elif step=='preview':
  from board import board
  board(Path('film'))
 elif step=='render':
  from export import render
  render(Path('film'))
 elif step=='score':
  import score
 elif step=='check':
  from export import qa
  qa(Path('film'))
 else:sys.exit('setup | models | voice | preview | score | render | check')
