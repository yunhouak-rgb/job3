import asyncio,base64,sys
from playwright.async_api import async_playwright
B='http://localhost:8765/'
FL={
'aptitude':("document.querySelector('#aptShareBtn')?0:0","""async()=>{answers=problems.map((p,i)=>i%3==2?(p.answer+1)%4:p.answer);showResult();document.getElementById('aptShareBtn').click();}"""),
'ncs':("","""async()=>{answers=problems.map((p,i)=>i%4==2?null:p.answer);showResult();document.getElementById('ncsCard').click();}"""),
'diagnosis':("","""async()=>{for(let i=1;i<=40;i++)answers[i]=i<=8?4:i<=16?3:i<=24?2:i<=32?5:3;window.backupToGoogleSheets=()=>{};showResults();await new Promise(r=>setTimeout(r,900));dxCard();}"""),
'worker-type':("","""async()=>{start();for(let i=0;i<20;i++)document.querySelectorAll('.choice')[i%5==0?1:0].click();wtCard();}"""),
'tools/career-interest-test':("","""async()=>{ptStart();const n=ITEMS.length;for(let i=0;i<n;i++)pickA('IA'.includes(ITEMS[i].d)?5:'SR'.includes(ITEMS[i].d)?3:2);ciCard();}"""),
'tools/job-saju':("","""async()=>{document.getElementById('sjBirth').value='1999-05-12';calc();sjCard();}"""),
'gsat':("","GSAT"),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w,h,t in [(390,844,'m'),(1366,768,'d')]:
            cx=await b.new_context(viewport={'width':w,'height':h},locale='ko-KR',timezone_id='Asia/Seoul',device_scale_factor=1)
            async def route(r):
                u=r.request.url
                if 'localhost' in u or 'jsdelivr' in u: await r.continue_()
                else: await r.abort()
            await cx.route('**/*',route)
            for f,(x,js) in FL.items():
                pg=await cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:120]))
                await pg.goto(B+f+'.html',wait_until='load');await pg.wait_for_timeout(500)
                if js=='GSAT':
                    await pg.evaluate("[...document.querySelectorAll('button')].filter(b=>/시작/.test(b.textContent)).pop().click()");await pg.wait_for_timeout(300)
                    for s in range(80):
                        k=await pg.evaluate("""()=>{if(!document.getElementById('gsRes').hidden)return 'done';const l=[...document.querySelectorAll('#gsQ li')];if(l.length)l[Math.floor(Math.random()*2)].click();const n=[...document.querySelectorAll('#gsExam button')].map(b=>b.textContent);const x=[...document.querySelectorAll('#gsExam button')].filter(b=>/다음|제출|채점|넘어가|끝내/.test(b.textContent)&&!b.disabled&&b.offsetParent)[0];if(x)x.click();return n.filter(z=>isNaN(z)).join('|');}""")
                        if k=='done':break
                    print(k)
                    if k=='done': await pg.evaluate("document.getElementById('gsCard').click()")
                else: await pg.evaluate(js)
                await pg.wait_for_timeout(2800)
                src=await pg.evaluate("document.querySelector('.jbc img')?.src||''")
                n=f.replace('/','_')
                if t=='m' and src.startswith('data'):open(f'/home/claude/ui/card-{n}.png','wb').write(base64.b64decode(src.split(',')[1]))
                await pg.screenshot(path=f'/home/claude/ui/cardui-{n}-{t}.png')
                print(t,f,len(src),await pg.evaluate("document.querySelector('.jbc__m')?.textContent"),er)
                await pg.close()
        await b.close()
asyncio.run(main())
