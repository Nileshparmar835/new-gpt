import json
from pathlib import Path
labels="""tank side|rear drums|worker by tank|tank profile|driver and tank|worker beside cab|cab pullout|road overhead|truck tracking|rear angle|first bend|tank side|tank incline|second bend|rear road|hazard diamond|worker beside rear|rear wheel|driver at shoulder|tank cutaway|wall detail|wall detail|cab profile|liquid section|wall section|tank front|blue rear|driver rear|road overhead|sunset ascent
worker wide|roller frontal|marking tool|crew daylight|sign overhead|windscreen pair|driver profile|road behind|crew lamp|car dark|windscreen|crew at lamp|cone foreground|side window|passenger close|driver side|direction sign|blank sign|road from high|blue sign|night lane|sunset roller|group sunset
stall rear|street stall|worker centre|worker and cart|gate pair|dark gate|headlamp road|night road|rear road|beam diagram|ray diagram|ray diagram|headlight|reflection chart|planet|vertical ray|lamp road|bright cart
field border|irrigated field|night doorway|field return|group fire|crowd daylight|farmer close|night blur|clock on wall|sunrise crops|aerial crop|crowd field|down arrows|up arrows|soil graphic|arrows|soil cross section|leaf|chart|crop detail|gauges|water graphic|farm dusk|moonlit field|farm house|road sunset
child heater|room wide|exterior|window sill|interior family|street night|blue window|heater glow|group outdoors|fire gathering|seated group|wide crowd|room corner|child bowl|bed heater|open wall|clock wall|blue interior|seated child|heat streaks|child high|bowl side|chair|standing child|doorway|alley|room wide
tunnel|taxi hotel|hotel front|road convoy|hotel tourists|taxi stand|driver group|pair doorway|sweep|mountain aerial|dust road|pass group|hotel trees|driver close|driver and cab|building|notice|taxi stand|road markings|car and people|pass sunset
cook and pot|mixer|cook portrait|cook centre|crowd|banquet aisle|wedding group|guests|kitchen table|cook profile|mixer table|wide tent|cook and jars|hall side|two cooks|equipment|serving row|cook side|mixer row|hot jar|jar boards|cook rear|jar close|cook centre|counter wide|pair
window|dark room|overhead bed|lit door|man and coals|street group|fire|alley roof|blue wall|glowing coals|open window|interior wall|carry|crowd|group|room corner|house section|red particles|gas section|family outside|shutter|air arrow|ajar window|smoke section|night alley|portrait
diary portrait|stall left|note graphic|road wide|customer pair|turban portrait|seller seated|cafe facade|truck|calendar|bus|kettle|seller writing|red turban|bus|traffic|diary|party group|crowd|party question|brain|party answer|turban pair|turban close|traffic|menu|empty counter|seller returns"""
def enrich():
 d=Path('analysis');data=json.load(open(d/'shot-breakdown.json'))
 for shots,row in zip(data.values(),labels.splitlines()):
  assert len(shots)==len(row.split('|')),(len(shots),row)
  for s,label in zip(shots,row.split('|')):
   s['sample_view']=label
   s['staging_estimate']='detail' if any(w in label for w in ['close','portrait','detail','graphic','diagram','chart']) else 'establishing' if any(w in label for w in ['wide','aerial','road','overhead','group']) else 'subject with context'
   s['lighting_estimate']='low key' if s['luma']<80 else 'bright' if s['luma']>160 else 'mid key'
 (d/'shot-breakdown.json').write_text(json.dumps(data,ensure_ascii=False,indent=1))
if __name__=='__main__':enrich()
