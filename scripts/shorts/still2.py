import json,sys
from playwright.sync_api import sync_playwright
from PIL import Image
S={'e2':lambda T,D:[0,T[1]+1.2,T[2]+.6,T[4]+1.3,T[5]+3.2,T[6]+2,T[6]+4.6,T[7]+4.8,T[9]+2.9,T[10]+2.5,T[10]+4.2],'e3':lambda T,D:[0,T[1]+.5,T[2]+3,T[3]+2.6,T[4]+2.4,T[5]+3.4,T[5]+5.2,T[6]+2.6,T[7]+3.6,T[8]+2.6,T[8]+5]}
with sync_playwright() as p:
    b=p.chromium.launch()
    for e in sys.argv[1:]:
        q=json.load(open(e+'/time.json')); g=b.new_page(viewport={'width':1080,'height':1920}); er=[]; g.on('pageerror',lambda x:er.append(str(x))); g.goto(f'file:///home/claude/work/yt/{e}/scene.html'); g.evaluate("document.fonts.ready"); g.wait_for_timeout(500)
        W=Image.new('RGB',(6*340,2*600),'#444'); f=0
        for i,s in enumerate(S[e](q['T'],q['D'])):
            g.evaluate(f"for(let i={f};i<{int(s*30)};i++)seek(i/30);seek({s})"); f=int(s*30); g.screenshot(path='/tmp/s.jpg',type='jpeg',quality=88); W.paste(Image.open('/tmp/s.jpg').resize((332,590)),((i%6)*340,(i//6)*600))
        W.save(f'/tmp/{e}.png'); print(e,er)
