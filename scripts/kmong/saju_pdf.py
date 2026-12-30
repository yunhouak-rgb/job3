#!/usr/bin/env python3
"""크몽 주문용 2027 취업운 PDF. 사용: python3 saju_pdf.py YYYY-MM-DD 이름 out.pdf [late]  (양력, late=밤 11시 30분 이후 출생)
계산과 풀이는 tools/job-saju.html의 함수·데이터를 그대로 쓴다. 생년월일은 파일에만 쓰고 저장소에 올리지 않는다."""
import sys,json,asyncio,re,html,os
from playwright.async_api import async_playwright
SITE=os.environ.get('SITE','/home/claude/work/job3-site');HERE=os.path.dirname(os.path.abspath(__file__))
birth,name,out=sys.argv[1:4];late='late' in sys.argv[4:]
JS='''([b,late])=>{const p=b.split('-').map(Number),i=dayIdx(p[0],p[1],p[2],late),st=i%10,br=i%12,dm=DM[st],yt=ten(st,3);
const rows=MONTHS.map(r=>[r,ten(st,r[2])]);const lb=x=>(x[0][0]===2026?'2026년 ':'')+x[0][1]+'월',mm=a=>rows.filter(x=>TG[x[1]][1][a]>=4).map(lb);const clean=s=>s.replace(/<[^>]+>/g,'');
return {gz:S[st]+B[br]+'일주',hj:HS[st]+HB[br],an:ACOL[Math.floor(st/2)]+' '+ANI[br][1],el:EL[Math.floor(st/2)],dm,yt:TG[yt][0],y27:clean(Y27[yt]),
rows:rows.map(x=>({y:x[0][0],m:x[0][1],gz:gz(x[0]),n:TG[x[1]][0],ax:TG[x[1]][1],t:TG[x[1]][2],d:clean(TG[x[1]][3]),k:x[1]})),
doc:mm(0),itv:mm(1),ok:mm(2),care:rows.filter(x=>x[1]==='geopjae').map(lb)}}'''
CSS='''@font-face{font-family:P;src:url(PretendardVariable.woff2);font-weight:100 900}@page{size:A4;margin:17mm 17mm 16mm}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:P;color:#1f2433;font-size:11.4pt;line-height:1.75;word-break:keep-all;letter-spacing:-.01em;-webkit-print-color-adjust:exact}
h1{font-size:34pt;line-height:1.25;letter-spacing:-.04em;font-weight:800}h2{font-size:18pt;letter-spacing:-.03em;line-height:1.4;margin:0 0 4mm;break-after:avoid}p{margin:0 0 3mm}
.cv{height:262mm;margin:0;padding:22mm 14mm;background:#f6ead2;border-radius:4mm;display:flex;flex-direction:column;justify-content:space-between;break-after:page}.cv .n{font-size:15pt;font-weight:600;margin-bottom:6mm}.cv .g{font-size:14pt;line-height:1.7}
section{margin:0 0 11mm}.mw{line-height:1.6}.pb{break-before:page}ul{padding-left:5mm}li{margin-bottom:1.4mm}
table{width:100%;border-collapse:collapse;border-top:.5mm solid #1f2433}td{padding:3mm 1mm;border-bottom:.25mm solid #dcd3bf;vertical-align:top}td:first-child{width:46mm;font-weight:700}
.ch{display:flex;align-items:flex-end;gap:2.2mm;height:52mm;margin:6mm 0 2mm}.ch div{flex:1;text-align:center;font-size:9.4pt;color:#6b6250}.ch i{display:block;border-radius:1mm 1mm 0 0;background:#ead9b4}.ch i.h{background:#c8892b}
.mo{break-inside:avoid;padding:3.5mm 0;border-bottom:.25mm solid #dcd3bf;display:grid;grid-template-columns:27mm 1fr 48mm;gap:5mm}.mo b.m{font-size:17pt;font-weight:800;line-height:1.2;display:block}.mo small{color:#7c735f;font-size:9.4pt}.mo h3{font-size:12.4pt;margin-bottom:1mm}.mo p{margin:0}
.ax{font-size:9.6pt;display:grid;grid-template-columns:9mm 1fr;gap:1.6mm 2mm;align-items:center;align-content:start;padding-top:1.4mm}.ax span{height:2.4mm;border-radius:2mm;background:#f1e8d3;overflow:hidden}.ax i{display:block;height:100%;background:#c8892b}
.nt{font-size:9.8pt;color:#6b6250;line-height:1.7}'''
e=html.escape;J=lambda a:', '.join(a)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page();await pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
        await pg.goto(f'file://{SITE}/tools/job-saju.html',wait_until='domcontentloaded');d=await pg.evaluate(JS,[birth,late]);dm=d['dm']
        bars=''.join(f'<div><i class="{"h" if r["ax"][2]>=4 else ""}" style="height:{r["ax"][2]*8}mm"></i>{r["m"]}월</div>' for r in d['rows'])
        mos=''.join(f'<div class="mo"><div><b class="m">{r["m"]}월</b><small>{r["y"]}년<br>{r["gz"]}</small></div><div><h3>{e(r["t"])}</h3><p>{e(r["d"])}</p><small>{e(r["n"])}</small></div><div class="ax">'+''.join(f'{n}<span><i style="width:{v*20}%"></i></span>' for n,v in zip(['서류','면접','합격'],r['ax']))+'</div></div>' for r in d['rows'])
        li=lambda a:'<ul>'+''.join(f'<li>{e(x)}</li>' for x in a)+'</ul>'
        H=f'''<meta charset=utf-8><style>{CSS}</style><div class="cv"><div><p class="n">{e(name)} 님</p><h1>2027 취업운<br>리포트</h1></div><div class="g"><b>{d["gz"]}({d["hj"]})</b><br>{d["an"]}, {d["el"]}의 기운<br>2026년 12월부터 2027년 12월까지</div><p class="nt" style="margin:0">재미로 보는 콘텐츠입니다. 합격 여부를 예측하거나 보장하지 않습니다.</p></div>
<section><h2>한눈에 보는 2027년</h2><table><tr><td>서류를 많이 넣을 달</td><td>{J(d["doc"]) or "고르게 준비하는 해입니다"}</td></tr><tr><td>면접에 강한 달</td><td>{J(d["itv"]) or "특별히 몰린 달이 없습니다"}</td></tr><tr><td>합격·입사운이 강한 달</td><td>{J(d["ok"]) or "특별히 몰린 달이 없습니다. 지원 수를 늘리세요"}</td></tr><tr><td>쉬어 갈 달</td><td>{J(d["care"]) or "없습니다"}</td></tr></table>
<div class="ch">{bars}</div><p class="nt">막대가 높을수록 합격·입사운이 강한 달입니다. 진한 막대는 5점 가운데 4점 이상인 달입니다.</p></section>
<section><h2>일하는 성향</h2><p>일간은 {e(dm[0])}({e(dm[1])})입니다.</p>{li(dm[2])}</section>
<section><h2>2027 정미년은 {e(d["yt"])}의 해</h2><p>{e(d["y27"])}</p></section>
<section class="pb mw"><h2>달마다 볼 것과 할 일</h2>{mos}</section>
<section class="pb"><h2>면접에서 쓰기 좋은 강점 문장</h2><p>그대로 외우지 말고, 실제로 있었던 일 하나를 붙여 쓰세요.</p>{li(dm[3])}</section>
<section><h2>자소서 소재를 찾는 질문</h2>{li(dm[4])}</section><section><h2>잘 맞는 자리</h2><p>{e(dm[5])}</p></section>
<section><h2>이 리포트를 읽는 법</h2><p class="nt">태어난 날의 일주를 계산하고, 일간과 그해·그달 천간의 관계(십신)로 서류·면접·합격의 흐름을 풀었습니다. 태어난 시간은 쓰지 않습니다. 달은 절기를 기준으로 바뀌므로 달의 첫 며칠은 앞 달의 흐름에 가깝습니다. 좋은 달을 기다리기보다 그달에 할 일을 정하는 달력으로 쓰세요.</p></section>'''
        t=f'{HERE}/_r.html';open(t,'w').write(H);await pg.goto('file://'+t);await pg.evaluate('document.fonts.ready')
        await pg.pdf(path=out,prefer_css_page_size=True,print_background=True);await b.close();os.remove(t)
asyncio.run(main())
