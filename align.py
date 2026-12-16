"""Optional independent ASR timing pass. Retain both the estimate and the decoded hypothesis."""
import json,sys
from pathlib import Path
from scipy.io.wavfile import read
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
d=Path(sys.argv[1]);sr,x=read(d/'Hindi.wav')
w=WhisperModel(sys.argv[2],device='cpu',compute_type='int8',cpu_threads=4)
segs,_=w.transcribe(resample_poly(x.astype('float32')/32768,16000,sr),language='hi',word_timestamps=True,beam_size=3,condition_on_previous_text=False)
words=[dict(start=a.start,end=a.end,heard=a.word.strip(),confidence=a.probability) for s in segs for a in s.words]
(d/'heard.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf8')
print(len(words))
