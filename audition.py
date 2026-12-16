from supertonic import TTS
from scipy.io.wavfile import write
import numpy as np
t=TTS(model_dir='models',auto_download=False,intra_op_num_threads=3)
for v in ['M1','M2','M3']:
 a,d=t.synthesize("अरे भैया, ये गिलास तो लीक हो रहा है!",voice_style=t.get_voice_style(v),lang='hi',speed=1.05,total_steps=6)
 print(a.shape,d,t.sample_rate);write('/tmp/'+v+'.wav',t.sample_rate,(a.flatten()*28000).astype('int16'))
