"cue list helper. project/cues_src.py calls add(time, sound_label, gain_db, **opts) for every visual event, then write(DUR)"
import os, json
HOME=os.environ.get('VID_HOME','/tmp/vid')
ID={s['name'].split('.')[0]:s['id'] for s in json.load(open(HOME+'/real-sfx/library_index.json'))['sounds']}
C=[]
def add(t,name,g=-6,**ex): C.append((round(max(0,t),3),name,g,ex))
# per-sound level corrections measured over videos 3-6 (dB)
QUIET={'time-clock':5,'click-rocker-firm':-4,'impact-light-firm':-6,'impact-light-hard':-3,'transform-deflate':-4,'impact-deep-soft':-14,'swish-medium':-3,'foley-plastic-slide':-8,'tone-step-1':-5,'tone-step-5':-6,'notification-success-pluck':-5,'pop-large-bubble':-6,'move-bounce':-12,'phone-vibrate-table':-9,'notification-success-ding-ding':-3,'notification-success-chime':-4,'impact-medium-firm':-8,'impact-heavy-firm':-3,'cinematic-slam-big':-3}
ADJ={'bass-sub-drop-short':-6,'foley-wood-slide':-6,'phone-vibrate-table':-2,'tone-step-1':-4}
def write(dur):
    cues=[]
    for t,name,g,ex in sorted(C,key=lambda c:c[0]):
        ex=dict(ex)
        if name.startswith(('impact-','boom-','sting-','cinematic-')): ex['highpass']=max(ex.get('highpass',0),220)
        c={'t':min(t,dur-0.2),'label':name,'id':ID[name],'gain_db':g+5+ADJ.get(name,0)+QUIET.get(name,0)}; c.update(ex); cues.append(c)
    json.dump({'video':HOME+'/sfx/voice_only.mp4','keep_audio':'yes','cues':cues},open(HOME+'/sfx/cues.json','w'),indent=1)
    print(len(cues),'cues,',len({c['label'] for c in cues}),'distinct')
