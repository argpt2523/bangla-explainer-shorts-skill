"word times of the voice over. T(line, k) = start second of word k (from 0) in SRT line (from 1)"
import os, json
D=json.load(open(os.environ.get('VID_HOME','/tmp/vid')+'/words.json'))
_L={}
for w in D['words']: _L.setdefault(w['line']+1,[]).append(w)
def T(n,k): return _L[n][k]['t0']
