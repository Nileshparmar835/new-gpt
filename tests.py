import json,re,sys,subprocess,pathlib,unittest
P=pathlib.Path
class Test(unittest.TestCase):
 def test_skills(self):
  files=list(P('.claude/skills').glob('*/SKILL.md'));self.assertEqual(len(files),151)
  for f in files:
   h=f.read_text(encoding='utf8').split('---')[1];self.assertIn('name: '+f.parent.name+'\n',h);self.assertTrue(json.loads(h.split('description: ')[1].splitlines()[0]))
 def test_hooks(self):
  for a,b in re.findall(r'(\d{10})  (\d+)',P('demo/Direction.md').read_text(encoding='utf8')):self.assertEqual(sum(map(int,a)),int(b))
 def test_shots(self):
  for k in ['demo','clock','orbit']:
   data=json.loads(P(k+'.json').read_text(encoding='utf8'))
   n=len(data['beats']);s=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {shots} from './"+data['module']+".mjs';console.log(JSON.stringify(shots))"]))
   self.assertEqual(n,len(s))
   for h in s:self.assertEqual(len(h['camera']),6)
   d=P(k)
   if (d/'QA.json').exists():
    qa=json.loads((d/'QA.json').read_text());self.assertEqual(qa['expected'],qa['decoded']);self.assertFalse(qa['darkOrWhite'])
    timeline=json.loads((d/'timeline.json').read_text(encoding='utf8'));self.assertEqual(len(timeline),n)
    for x,y in zip(timeline,timeline[1:]):self.assertAlmostEqual(x['until'],y['start'])
class StoryTests(unittest.TestCase):
 def setUp(self):
  from story import compile_plan,read
  self.plan=read(P("stories/relay.json"))
  self.compile=compile_plan
 def test_compilation(self):
  cfg,r=self.compile(self.plan)
  self.assertEqual(r["shortlist"],[1,5,2])
  self.assertEqual(cfg["beats"][-1][0],r["ending"])
  self.assertEqual(cfg["cast"]["ask"],"M2")
 def test_recycled_ending(self):
  with self.assertRaises(ValueError):
   self.compile(self.plan,[("different",self.plan["beats"][-1]["line"])])
 def test_bad_sources(self):
  self.plan["sources"].pop()
  with self.assertRaises(ValueError):self.compile(self.plan)
 def test_duplicate(self):
  self.plan["hooks"][2]=self.plan["hooks"][1]
  with self.assertRaises(ValueError):self.compile(self.plan)
 def test_late_clue(self):
  self.plan["clues"][0]["plant"]="loop"
  with self.assertRaises(ValueError):self.compile(self.plan)
 def test_payoff(self):
  self.plan["beats"][-1]["line"]="और फिर मेरी आँख खुल गई।"
  with self.assertRaises(ValueError):self.compile(self.plan)
 def test_out_of_order(self):
  self.plan["beats"][2]["stage"]="payoff"
  with self.assertRaises(ValueError):self.compile(self.plan)
class PerformanceTests(unittest.TestCase):
 def test_profiles(self):
  import performance as p,numpy as np
  self.assertEqual(len(p.PRESETS),25)
  sr=48000
  x=.2*np.sin(np.arange(sr//3)*2*np.pi*170/sr)
  for mood in p.PRESETS:
   d=p.direction(mood,"आवाज़")
   y=p.act(x,sr,"आवाज़",d)
   self.assertTrue(np.isfinite(y).all() and len(y)==len(x) and max(abs(y))<1)
  self.assertEqual(p.direction("डर","आवाज़")["profile"],"fear")
  self.assertTrue(p.direction("unknown","आवाज़")["fallback"])
 def test_pause(self):
  import performance as p,numpy as np
  a=np.r_[np.ones(8000),np.zeros(16000),np.ones(8000)]
  b=p.retime(a,48000,.55)
  self.assertLess(len(b),len(a))
  self.assertEqual(a.sum(),b.sum())
 def test_strength(self):
  from performance import direction
  with self.assertRaises(ValueError):direction("joy","हाँ",{"strength":9})
  with self.assertRaises(ValueError):direction("fear","हाँ",{"emphasis":"गलत"})
 def test_compiled_delivery(self):
  from story import compile_plan,read
  brief=read(P("stories/relay.json"))
  brief["beats"][0].update(emphasis="रेस",strength=1.15)
  cfg,_=compile_plan(brief)
  self.assertEqual(cfg["delivery"]["monitor"]["emphasis"],"रेस")
if __name__=='__main__':unittest.main()
