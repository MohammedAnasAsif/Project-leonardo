from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro('model.onnx','voices.bin')
for i,s in enumerate(open('lines.txt',encoding='utf-8-sig')):
 a,r=k.create(' ˈeɪ ˈaɪ '.join(k.tokenizer.phonemize(v) if v.strip() else '' for v in s.strip().split('A I')),is_phonemes=True,voice='af_heart',speed=.97,lang='en-us')
 sf.write(f'{i}.wav',a,r)
 print(i,len(a)/r,flush=True)


