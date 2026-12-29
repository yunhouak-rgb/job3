import asyncio
from playwright.async_api import async_playwright
FILL={'dday':"",'word-count':"wcInput.value='좋은 자소서는 짧은 문장으로 씁니다. '.repeat(30);wcInput.dispatchEvent(new Event('input',{bubbles:true}))",
'neis-byte-counter':"nT.value='수업에서 발표를 맡아 자료를 정리함. '.repeat(20);nT.dispatchEvent(new Event('input',{bubbles:true}))",
'career-length':"const i=document.querySelectorAll('#cr input[type=date]');i[0].value='2023-03-02';i[1].value='2026-02-28';i.forEach(x=>x.dispatchEvent(new Event('input',{bubbles:true})))",
'annual-leave':"jD.value='2024-03-04';jD.dispatchEvent(new Event('input',{bubbles:true}));wD.value='300';wD.dispatchEvent(new Event('input',{bubbles:true}))",
'salary':"salaryInput.value=3600;calcSalary()",'severance':"joinDate.value='2022-01-01';leaveDate.value='2027-01-01';monthlyPay.value=300;calcSeverance()",
'unemployment-benefit':"monthlyPay.value=3000000;fillMonthly();age.value=34;insYears.value=4;calcUI()",'weekly-holiday-pay':"weekHours.value=20;useMin();calcHoli()"}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w in (340,700):
            cx=await b.new_context(viewport={'width':w,'height':600},locale='ko-KR',timezone_id='Asia/Seoul')
            for s,js in FILL.items():
                pg=await cx.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:150]))
                await pg.goto(f'http://localhost:8765/embed/{s}.html');await pg.wait_for_timeout(350)
                if js: await pg.evaluate("()=>{"+js+"}")
                await pg.wait_for_timeout(250)
                print(w,s,await pg.evaluate('[document.body.scrollHeight,document.documentElement.scrollWidth]'),er)
                await pg.screenshot(path=f'/home/claude/ui/emb-{s}-{w}.png',full_page=True);await pg.close()
        await b.close()
asyncio.run(main())
