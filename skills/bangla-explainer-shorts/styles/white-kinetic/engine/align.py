import os, re, json, numpy as np, subprocess, unicodedata
HOME=os.environ.get('VID_HOME','/tmp/vid')
raw=subprocess.run(['ffmpeg','-v','error','-i',HOME+'/voice.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
env=np.sqrt(np.convolve(a**2,np.ones(320)/320,'same')[::160]+1e-10); db=20*np.log10(env)
def ts(s):
    h,m,r=s.split(':'); s2,ms=r.split(','); return int(h)*3600+int(m)*60+int(s2)+int(ms)/1000
lines=[]
for b in open(HOME+'/voice.srt',encoding='utf-8').read().strip().split('\n\n'):
    l=b.strip().split('\n'); t0,t1=[ts(x.strip()) for x in l[1].split('-->')]; lines.append((t0,t1,' '.join(l[2:])))
def weight(w):
    core=re.sub(r'[^\u0980-\u09FF]','',w)
    n=sum(1 for ch in core if unicodedata.category(ch)=='Lo')
    vs=sum(1 for ch in core if unicodedata.category(ch) in('Mc','Mn') and ch not in '\u09cd\u09bc')
    lat=sum(1 for ch in w if ch.isascii() and ch.isalpha()); dig=sum(1 for ch in w if ch.isdigit())
    return n+0.5*vs+0.6+0.9*lat+1.6*dig
sp=db>-40; segs=[]; i=0; n=len(sp)
while i<n:
    if sp[i]:
        j=i
        while j<n and (sp[j] or (j+14<n and sp[j:j+14].any())): j+=1
        segs.append((i/100,j/100)); i=j
    else: i+=1
def speech(t0,t1): return sum(max(0,min(b,t1+0.05)-max(a,t0-0.05)) for a,b in segs)
lw=[sum(weight(w) for w in L[2].split()) for L in lines]
rr=np.array([lw[i]/max(0.3,speech(L[0],L[1])) for i,L in enumerate(lines)]); med=np.median(rr)
sus=[(x/med>1.3 or x/med<0.75) for x in rr]
# blocks
blocks=[]; cur=[0]
for i in range(1,len(lines)):
    blocks.append(cur); cur=[i]
blocks.append(cur)
rate=1/med
words=[]
for bl in blocks:
    t0=lines[bl[0]][0]; t1=lines[bl[-1]][1]
    sg=[(max(a,t0-0.08),min(b,t1+0.08)) for a,b in segs if b>t0-0.05 and a<t1+0.05]
    W=[]
    for li in bl:
        for w in lines[li][2].split(): W.append((w,li))
    wt=np.array([weight(w) for w,_ in W]); cw=np.concatenate([[0],np.cumsum(wt)])
    punct=[1 if re.search(r'[,।?!.]$',w) else 0 for w,_ in W]
    lstart={}
    k=0
    for li in bl: lstart[k]=lines[li][0]; k+=len(lines[li][2].split())
    S=len(sg); NW=len(W); INF=1e18
    dp=np.full((S+1,NW+1),INF); bk=np.zeros((S+1,NW+1),int); dp[0,0]=0
    for s in range(1,S+1):
        d=sg[s-1][1]-sg[s-1][0]; st=sg[s-1][0]
        for w in range(NW+1):
            best=dp[s-1,w]+(1.0 if d<0.45 else 60.0); arg=w
            for v in range(w-1,max(0,w-45)-1,-1):
                if dp[s-1,v]>=INF: continue
                exp=(cw[w]-cw[v])*rate
                c=dp[s-1,v]+((d-exp)**2)/(0.3+0.25*exp)
                if not punct[w-1] and w<NW: c+=2.0
                if v in lstart and abs(lstart[v]-st)<0.15: c-=1.0
                if c<best: best=c; arg=v
            dp[s,w]=best; bk[s,w]=arg
    asg=[]; w=NW
    for s in range(S,0,-1):
        v=bk[s,w]; asg.append((s-1,v,w)); w=v
    asg.reverse()
    for s,v,w in asg:
        if w==v: continue
        a0,a1=sg[s]; cum=(cw[v:w+1]-cw[v])/(cw[w]-cw[v]); b=list(a0+cum*(a1-a0))
        for k in range(1,len(b)-1):
            c=int(b[k]*100); lo=max(c-12,int(b[k-1]*100)+8); hi=min(c+12,int(b[k+1]*100)-8)
            if hi>lo:
                j=lo+int(np.argmin(db[lo:hi]))
                if db[j]<np.median(db[int(a0*100):int(a1*100)])-6: b[k]=j/100
        for k in range(v,w):
            words.append({'w':W[k][0],'t0':round(b[k-v],3),'t1':round(b[k-v+1],3),'line':W[k][1],'seg':round(a0,2)})
json.dump({'lines':lines,'words':words},open(HOME+'/words.json','w'),ensure_ascii=False,indent=0)
print(len(words), [ [x+1 for x in b] for b in blocks if len(b)>1])
for li in range(len(lines)):
    ws=[x for x in words if x['line']==li]
    if abs(ws[0]['t0']-lines[li][0])>0.3 or abs(ws[-1]['t1']-lines[li][1])>0.3:
        print(li+1,'srt %.2f-%.2f al %.2f-%.2f'%(lines[li][0],lines[li][1],ws[0]['t0'],ws[-1]['t1']))
