#!/usr/bin/env python3
"review sheets of a finished video: one labelled frame every STEP seconds. usage: sheet.py video.mp4 outprefix [step=1.0]"
import sys, subprocess
v,out=sys.argv[1],sys.argv[2]; step=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',v,'-vf',
 f"fps=1/{step},scale=270:480,drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=16:fontcolor=red:box=1,tile=5x3",'-q:v','3',out+'_%02d.jpg'],check=True)
