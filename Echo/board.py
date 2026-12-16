from PIL import Image,ImageDraw,ImageFont
import json,subprocess as sp
def board(d):
 sp.run(['node','render.mjs',d,'preview','540'],check=True)
 b=json.load(open(d/'timeline.json'));shots=json.load(open(d/'shots.json'))
 cols=5 if len(b)>4 else len(b);pw=228;ph=405 if not json.load(open(d/'config.json')).get('landscape') else 128
 im=Image.new('RGB',(24+cols*(pw+14),105+((len(b)+cols-1)//cols)*(ph+46)),'#151f29');a=ImageDraw.Draw(im)
 def font(n):
  try:return ImageFont.truetype('DejaVuSans.ttf',n)
  except:return ImageFont.load_default(size=n)
 a.text((24,22),'ECHO    •    FRAME PLAN    /    '+str(len(b))+' SHOTS',font=font(32),fill='#ff876d')
 a.text((26,65),f"HINDI     •     {b[-1]['until']:.2f} s     /     30 FPS",font=font(16),fill='white')
 story=['# Shot plan','Camera columns give aim x, y, magnification and changes by the end of the shot. All transitions cut on speech beats. Word boundaries in timeline.json are estimated.','']
 for j,(s,h) in enumerate(zip(b,shots)):
  x=20+j%cols*(pw+14);y=99+j//cols*(ph+46)
  im.paste(Image.open(d/f'{j+1}.jpg').resize((pw,ph),Image.Resampling.LANCZOS),(x,y))
  a.text((x,y+ph+6),f"{j+1:02}    {s['start']:05.2f}   {s['emotion'].upper()}",font=font(15),fill='#fce5ae')
  story.extend([f"## {j+1:02}  /  {s['start']:.2f}–{s['until']:.2f} s  •  {s['until']-s['start']:.2f} s",s['text'],'',h['action']+f" • {h['face']} • {s['emotion']} • {s['fx']} at {s['cue']:.2f} s",str(h['camera']),''])
 im.save(d/'Preview.jpg',quality=94);(d/'Storyboard.md').write_text('\n'.join(story),encoding='utf8')
 (d/'Hindi.md').write_text('# '+json.load(open(d/'config.json'))['topic']+'\n\n'+'\n\n'.join(s['text'] for s in b),encoding='utf8')
if __name__=='__main__':
 from pathlib import Path
 board(Path('demo'))
