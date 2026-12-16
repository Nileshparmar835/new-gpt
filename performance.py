"""Local Hindi performance direction. Contours are relative to each actor."""
from pathlib import Path
import json
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.ndimage import gaussian_filter1d
from scipy.io import wavfile
import parselmouth as pm
from parselmouth.praat import call

# speed ratio, internal pause ratio, dB, local F0 range, semitone contour
PRESETS = {
 'neutral': (1,1,0,1,[0,0,0]),
 'warm': (.99,.9,.2,1.16,[.45,1,.1,.7,-.6]),
 'joy': (1.04,.78,.8,1.24,[1,2,.5,1.8,.25]),
 'playful': (1.02,.85,.4,1.32,[.6,1.7,-.35,1.35,.2]),
 'curious': (.99,.9,0,1.24,[.6,.1,1.1,.2,1.6]),
 'confused': (.97,1.04,-.1,1.28,[1.7,0,.4,1.7,-.3]),
 'excited': (1.06,.7,1,1.23,[1.4,2.4,1,2.1,.6]),
 'surprise': (1.02,.81,.8,1.32,[2.4,1.7,.6,1.4,-.3]),
 'anxious': (1.04,.76,.45,1.32,[1.3,.4,1.7,.7,1.4,-.35]),
 'fear': (.99,1.02,-.8,1.19,[1.35,1.8,.35,1,-.85]),
 'panic': (1.07,.56,1.45,1.32,[2.3,1.2,3,1,1.9,.25]),
 'urgent': (1.04,.62,1.35,1.27,[2.25,1.25,1,2.3,1,.35]),
 'anger': (1.02,.72,1.5,1.25,[1.2,2,.25,1.4,-1.2]),
 'sad': (.94,1.18,-1.35,.93,[.15,-.5,-.2,-.85,-1.6]),
 'grief': (.93,1.24,-1.7,1.03,[.55,-.45,.6,-1,-1.8]),
 'hushed': (.95,1.05,-2.05,.84,[-.3,-1,-.45,-1.4]),
 'suspense': (.96,1.05,-.75,1.1,[.2,.9,-.4,.25,-1.25]),
 'dread': (.94,1.12,-1.2,.97,[.1,-.55,.2,-1.1,-1.65]),
 'ominous': (.95,1.1,-.35,.83,[-.55,-1.25,-.75,-1.8]),
 'relief': (.98,1,-.35,1.12,[1,.9,-.55,-.4,-1.2]),
 'pleading': (.98,1,-.1,1.22,[1.35,.45,1.65,.4,-.6]),
 'confident': (1.02,.86,.65,1.08,[.1,.9,.3,.75,-1.05]),
 'sleepy': (.97,1.04,-1.2,.83,[-.8,-.3,-1.3]),
 'hesitant': (.97,1.12,-.5,1.13,[.45,-.4,.95,-.25]),
 'intimate': (.98,.95,-.7,1.07,[.25,.75,-.1,.2,-.8]),
}
GROUPS={
 'warm':'happy kind friendly familiar gentle memory casual calm affection love नरम',
 'joy':'laugh delighted happiness खुशी खुश', 'playful':'comedy teasing tease amused cheeky',
 'curious':'question curiosity puzzled सवाल जिज्ञासा','surprise':'stunned shock surprised disbelief astonished हैरानी',
 'confused':'confusion unsure', 'excited':'excitement thrill उत्साह',
 'fear':'afraid scared worried tremble terrified डर', 'anxious':'nervous unease uneasy wary चिंता',
 'panic':'alarm frantic घबराहट', 'urgent':'rush warning urgent urgency shouting जल्दी',
 'anger':'angry furious rage गुस्सा', 'sad':'sombre sad sorrow sadness अकेलापन उदासी',
 'grief':'cry crying heartbreak दुख', 'hushed':'whisper whispering quiet secret फुसफुसाहट',
 'suspense':'listen wait waiting tense counting mystery tension suspenseful रहस्य',
 'dread':'horror grave haunting realisation realization horror भय', 'ominous':'villain sinister ghost coax eerie',
 'relief':'relieved exhausted राहत', 'pleading':'plead begging fragile', 'confident':'explain plain explainers serious',
 'intimate':'confiding tender close', 'hesitant':'hesitate hesitation', 'neutral':'perfect imitate copy'
}
ALIASES={alias:k for k,items in GROUPS.items() for alias in items.split()}
def direction(mood,text,override=None):
    key=mood.lower().strip()
    key=ALIASES.get(key,key)
    fallback=key not in PRESETS
    if fallback:key='curious' if text.endswith('?') else 'neutral'
    speed,pause,db,extent,pitch=PRESETS[key]
    d=dict(profile=key,fallback=fallback,pace=speed,pause_scale=pause,gain_db=db,
           range_scale=extent,pitch=pitch,strength=1,emphasis='',phone=False)
    for name,value in (override or {}).items():
        if name not in d or name in ('profile','fallback'):
            raise ValueError('Unknown direction: '+name)
        d[name]=value
    for field,lo,hi in [('strength',0,1.5),('pace',.8,1.25),('pause_scale',.4,1.6),
                        ('gain_db',-6,4),('range_scale',.65,1.6)]:
        if not lo<=d[field]<=hi:raise ValueError('Unsafe setting: '+field)
    if not 2<=len(d['pitch'])<=32 or not all(-6<=v<=6 for v in d['pitch']):
        raise ValueError('Invalid pitch contour')
    if d['emphasis'] and d['emphasis'] not in text:raise ValueError('Emphasis absent from line: '+d['emphasis'])
    if not isinstance(d['phone'],bool):raise ValueError('phone must be boolean')
    return d

def retime(a,sr,scale):
    """Only edit the central quiet region of sustained internal gaps."""
    if scale==1:return a
    h=sr//100
    rms=np.sqrt(np.mean(a[:len(a)//h*h].reshape(-1,h)**2,axis=1))
    low=rms<.004
    borders=np.flatnonzero(np.diff(np.r_[False,low,False])).reshape(-1,2)
    for i,j in borders[::-1]:
        if i==0 or j==len(low) or j-i<14:continue
        mid=(i+j)*h//2
        change=int(np.clip((j-i)*h*(scale-1),-(j-i-9)*h,.095*sr))
        if change<0:
            left=mid+change//2; right=left-change
            w=np.linspace(0,1,h)
            a=np.r_[a[:left],(1-w)*a[left:left+h]+w*a[right:right+h],a[right+h:]]
        elif change:
            a=np.r_[a[:mid],np.zeros(change),a[mid:]]
    return a

def act(a,sr,text,d):
    """Phrase-level PSOLA. Preserve each speaker's median pitch and unvoiced sounds."""
    a=np.asarray(a,dtype=float)
    strength=d['strength']
    if strength==0:return a.copy()
    if len(a)<.09*sr or np.max(np.abs(a))<.003:raise ValueError('Missing speech: '+text)
    pos=np.linspace(0,1,len(a))
    stress=np.zeros_like(pos)
    if d['emphasis']:
        word=d['emphasis']
        mid=(text.index(word)+len(word)/2)/len(text)
        energy=gaussian_filter1d(np.abs(a[::48]),22)
        centers=np.linspace(0,1,len(energy))
        index=np.argmax(energy*np.exp(-.5*((centers-mid)/.068)**2))
        stress=np.exp(-.5*((pos-centers[index])/max(.039,.105*sr/len(a)))**2)
    curve=np.interp(pos,np.linspace(0,1,len(d['pitch'])),d['pitch'])
    m=call(pm.Sound(a,sr),'To Manipulation',.008,65,440)
    tier=call(m,'Extract pitch tier')
    pts=[(call(tier,'Get time from index',j),call(tier,'Get value at index',j))
         for j in range(1,call(tier,'Get number of points')+1)]
    if pts and (np.any(curve) or d['range_scale']!=1 or d['emphasis']):
        base=np.median([f for _,f in pts])
        for j,(time,f) in enumerate(pts,1):
            k=min(int(time*sr),len(a)-1)
            local=np.clip(12*np.log2(f/base),-4,4)
            change=curve[k]+(d['range_scale']-1)*local+1.12*stress[k]
            if d['profile'] in ('fear','panic','grief','pleading'):
                change+=.17*np.sin(time*31)*np.sin(time*4)
            value=f*2**(np.clip(change*strength,-4.4,4.4)/12)
            call(tier,'Remove point',j)
            call(tier,'Add point',time,value)
        call([tier,m],'Replace pitch tier')
        a=call(m,'Get resynthesis (overlap-add)').values[0][:len(pos)]
        a=np.pad(a,(0,len(pos)-len(a)))
    if d['phone']:
        a=sosfilt(butter(2,[205,4050],fs=sr,btype='bandpass',output='sos'),a)
    gain=d['gain_db']+.38*curve+1.75*stress
    if d['profile'] in ('sad','grief','relief','hushed','dread'):gain-=1.5*pos**3
    a=a*10**(strength*gain/20)
    # Only soften peaks. Quiet syllables retain their original dynamic range.
    high=abs(a)>.68
    a[high]=np.sign(a[high])*(.68+.24*np.tanh((abs(a[high])-.68)/.24))
    return a

def direct(folder,beats,settings=None):
    """Read dry audio once. Never apply processing twice on repeat mixes."""
    sr,x=wavfile.read(folder/'Hindi.wav')
    x=x.astype(float)/32768
    result=x.copy()
    for i,b in enumerate(beats):
        d=b.get('delivery') or direction(b['emotion'],b['text'])
        if settings:
            d={**d,**{k:settings[i][k] for k in ['pitch','phone'] if k in settings[i]}}
        lo,hi=round(b['start']*sr),round(b['end']*sr)
        result[lo:hi]=act(x[lo:hi],sr,b['text'],d)
    wavfile.write(folder/'Performance.wav',sr,np.int16(np.clip(result,-.99,.99)*32767))
    return sr,result
