"""Audition a Hindi script without rendering scenes. Output both takes at matched loudness."""
import argparse,json,subprocess as sp
from pathlib import Path
from voice import build

def encode(source,target):
    sp.run(['ffmpeg','-v','error','-y','-i',source,'-af','loudnorm=I=-16:TP=-1.8:LRA=10',
            '-ar','48000','-b:a','192k',target],check=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    folder=args.output
    folder.mkdir(parents=True,exist_ok=True)
    if (folder/'config.json').exists() or (folder/'Film.mp4').exists():
        parser.error('Use a separate audition folder, apart from production audio.')
    cfg=json.loads(args.config.read_text(encoding='utf8'))
    build(cfg,folder)
    for name in ['Hindi','Performance']:
        encode(folder/(name+'.wav'),folder/(name+'.mp3'))
    sp.run(['ffmpeg','-v','error','-y','-i',folder/'Hindi.mp3','-i',folder/'Performance.mp3',
            '-filter_complex','[0:a]apad=pad_dur=0.85[before];[before][1:a]concat=n=2:v=0:a=1[ab]',
            '-map','[ab]','-b:a','192k',folder/'Compare.mp3'],check=True)
    beats=json.loads((folder/'timeline.json').read_text(encoding='utf8'))
    fallback=[b['shot'] for b in beats if b['delivery']['fallback']]
    print(f"First dry, then directed after 0.85 seconds of silence. Each pass {beats[-1]['until']:.2f}s.")
    if fallback:print('Review unrecognized emotions:',fallback)

if __name__=='__main__':main()
