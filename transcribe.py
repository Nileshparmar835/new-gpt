import numpy as np,subprocess
import sys,glob,json
from faster_whisper import WhisperModel
w=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=4)
for i,f in enumerate(sorted(glob.glob(sys.argv[2]+'/*.mp4'))):
 s,_=w.transcribe(np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-']),dtype='float32'),language='hi',beam_size=1,word_timestamps=True,condition_on_previous_text=False)
 json.dump([[round(a.start,2),round(a.end,2),a.word] for b in s for a in b.words],open(f'analysis/asr{i}.json','w'),ensure_ascii=False);print(i,flush=True)
