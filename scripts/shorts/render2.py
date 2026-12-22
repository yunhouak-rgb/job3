import json,subprocess,sys,os
from playwright.sync_api import sync_playwright
E=json.load(open(sys.argv[2]+'/time.json'))['END']; F=int(E*30); part=int(sys.argv[1]); H=F//2; a,b=(0,H) if part==0 else (H,F)
o=f'{sys.argv[2]}/p{part}.tmp.mp4'
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-g','60',o],stdin=subprocess.PIPE)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1080,'height':1920}); g.goto('file:///home/claude/work/yt/'+sys.argv[2]+'/scene.html'); g.evaluate("document.fonts.ready"); g.wait_for_timeout(600)
    if a: g.evaluate(f"for(let i={max(0,a-150)};i<{a};i++)seek(i/30)")
    for i in range(a,b): g.evaluate(f'seek({i}/30)'); ff.stdin.write(g.screenshot(type='jpeg',quality=92))
ff.stdin.close(); assert ff.wait()==0; os.rename(o,f'{sys.argv[2]}/p{part}.mp4')
