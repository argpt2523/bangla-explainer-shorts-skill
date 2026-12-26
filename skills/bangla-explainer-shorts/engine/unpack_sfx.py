import json,os,subprocess,sys,wave
import numpy as np

src,out=sys.argv[1],sys.argv[2]
for pack,info in json.load(open(os.path.join(src,'index.json'))).items():
    ch=info['channels']
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',os.path.join(src,pack+'.flac'),'-f','s16le','-'],capture_output=True,check=True).stdout
    data=np.frombuffer(raw,np.int16).reshape(-1,ch)
    for name,start,frames,own in info['sounds']:
        path=os.path.join(out,pack,name+'.wav')
        os.makedirs(os.path.dirname(path),exist_ok=True)
        with wave.open(path,'wb') as w:
            w.setnchannels(own);w.setsampwidth(2);w.setframerate(48000)
            w.writeframes(data[start:start+frames,:own].tobytes())
