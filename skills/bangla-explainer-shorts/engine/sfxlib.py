"cue list helper. project/cues_src.py calls add(time, sound_label, gain_db, **opts) for every visual event, then write(DUR)"
import os, json
HOME=os.environ.get('VID_HOME','/tmp/vid')
ID={os.path.splitext(os.path.basename(s['path']))[0]:s['id'] for s in json.load(open(HOME+'/real-sfx/library_index.json'))['sounds']}
C=[]
def add(t,name,g=-6,**ex):
    if name not in ID:
        raise SystemExit(f"sound '{name}' is not in the six bundled packs: use a file name from {HOME}/sfxwav, or ask the user for another zip")
    C.append((round(max(0,t),3),name,g,ex))
def write(dur):
    cues=[]
    for t,name,g,ex in sorted(C,key=lambda c:c[0]):
        ex=dict(ex)
        if name.startswith('impact') and '_heavy' in name: ex['highpass']=max(ex.get('highpass',0),220)
        c={'t':min(t,dur-0.2),'label':name,'id':ID[name],'gain_db':g+5}; c.update(ex); cues.append(c)
    json.dump({'video':HOME+'/sfx/voice_only.mp4','keep_audio':'yes','cues':cues},open(HOME+'/sfx/cues.json','w'),indent=1)
    print(len(cues),'cues,',len({c['label'] for c in cues}),'distinct')
