"subtitles on/off for this video: the SUBTITLES variable, else the choice setup.sh saved in the build folder"
import os

def subtitles(home):
    v=os.environ.get('SUBTITLES','').strip().lower()
    f=os.path.join(home,'subtitles.txt')
    if not v and os.path.exists(f): v=open(f).read().strip()
    if v not in ('on','off'): raise SystemExit('subtitles not chosen: ask the user, then run setup.sh with SUBTITLES=on or SUBTITLES=off')
    return v=='on'
