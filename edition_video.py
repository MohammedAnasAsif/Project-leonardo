"""Pair the issue cover with the existing captioned Reel. Provide a score-only release option."""
from pathlib import Path
import numpy as np, soundfile as sf, math, subprocess,json
root=Path('.local/edition3')
ff=json.loads(Path('.local/config.json').read_text(encoding='utf-8-sig'))['ffmpeg']
length=[math.ceil(sf.info(f'{i}.wav').frames/1000)+10 for i in range(10)]+[204]
t=np.arange(sum(length)*1000)/24000
mix=np.zeros_like(t)
for i,note in enumerate([146.83,174.61,130.81,110,146.83,196,174.61,130.81,110,146.83,146.83]):
 k=sum(length[:i])*1000
 u=t[:min(len(t)-k,24000*7)]
 for j,m in enumerate([1,1.5,2,3,4.01]):
  v=np.maximum(0,u-j*.19)
  mix[k:k+len(u)]+=.021*np.sin(2*np.pi*note*m*v)*np.exp(-v*.59)*(1-np.exp(-v*14))
for k in range(0,len(t)-2400,24000):
 u=t[:2400];mix[k:k+2400]+=.034*np.sin(2*np.pi*1230*u)*np.exp(-u*94)
mix*=np.clip((t[-1]-t)/1.6,0,1)
sf.write(root/'score.wav',mix*.54/max(abs(mix)),24000)
def run(*args):
 subprocess.run([ff,'-threads','2','-filter_complex_threads','1','-hide_banner','-loglevel','error','-y',*args],check=True,timeout=500)
# Preserve the caption band. The original issue's opening runs to the first clip boundary.
run('-i','Leonardo.mp4','-i',root/'metr/01.png','-filter_complex',f"[1:v]scale=864:1080,pad=1080:1300:108:172:color=0x111111[front];[0:v][front]overlay=0:0:enable='lt(n,{length[0]})'[v]",'-map','[v]','-map','0:a','-c:v','libx264','-threads','2','-crf','16','-preset','ultrafast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',root/'narrated.mp4')
run('-i',root/'narrated.mp4','-i',root/'score.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',root/'music.mp4')
run('-i',root/'music.mp4','-vf','fps=1/4,scale=216:384,tile=4x3','-frames:v','1',root/'reel.jpg')
for f in ('music','narrated'):run('-xerror','-i',root/(f+'.mp4'),'-f','null','-')
