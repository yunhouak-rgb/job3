import json,re,html
S='/home/claude/work/job3-site/';Q=json.load(open('gsat.json'))
t=open(S+'ncs.html',encoding='utf-8').read()
TI='GSAT 모의고사 무료 50문항 (수리 20·추리 30 실전 타이머·해설)';H1='GSAT 모의고사 무료<br>수리 20문항 · 추리 30문항'
DE='GSAT 모의고사 50문항을 가입 없이 무료로 풉니다. 수리논리 30분, 추리 30분 타이머로 실전처럼 풀고 유형별 점수와 해설을 바로 확인하세요.'
U='https://jobok.co.kr/gsat'
FAQ=[('GSAT는 몇 문항이고 시간은 얼마인가요?','수리논리 20문항 30분, 추리 30문항 30분으로 모두 50문항 60분입니다. 이 모의고사도 문항 수와 시간을 똑같이 맞췄습니다. 실제 구성은 바뀔 수 있어 응시 안내가 기준입니다.'),
('이 모의고사는 기출문제인가요?','아닙니다. 유형을 연습하도록 직접 만든 문제입니다. 실제 출제 문항을 옮기지 않았습니다.'),
('GSAT에서 계산기를 쓸 수 있나요?','쓸 수 없습니다. 자료해석은 어림 계산과 대소 비교로 푸는 연습이 필요합니다.'),
('GSAT 문제를 다 못 풀면 찍어도 되나요?','오답 감점이 있는지는 회차별 응시 안내에서 확인해야 합니다. 안내를 확인하기 전에는 아는 문제를 먼저 끝내는 순서로 연습하는 편이 안전합니다.'),
('2027년 상반기 GSAT는 언제인가요?','2026년 12월 29일 기준으로 발표 전입니다. 2026년에는 상반기 4월 25~26일, 하반기 10월 24~25일에 치러졌습니다.')]
LD=[{"@context":"https://schema.org","@type":"WebApplication","name":"GSAT 모의고사 무료 50문항","description":DE,"url":U,"applicationCategory":"EducationalApplication","operatingSystem":"Web","inLanguage":"ko-KR","offers":{"@type":"Offer","price":"0","priceCurrency":"KRW"}},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"홈","item":"https://jobok.co.kr/"},{"@type":"ListItem","position":2,"name":"진단·테스트","item":"https://jobok.co.kr/tests"},{"@type":"ListItem","position":3,"name":"GSAT 모의고사","item":U}]},
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
hd=t[:t.find('</head>')]
hd=re.sub(r'<title>.*?</title>',f'<title>{TI} | 좋은 취업</title>',hd)
hd=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+DE,hd)
hd=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+TI,hd);hd=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+DE,hd)
hd=hd.replace('https://jobok.co.kr/ncs"',U+'"')
hd=re.sub(r'\s*<script type="application/ld\+json">(?:(?!</script>).)*</script>','',hd,flags=re.S)
hd=re.sub(r'\s*<style>.*?</style>','',hd,flags=re.S)
CSSP='''<style>
.gs{max-width:860px;}.apt-hero{padding:calc(var(--header-h) + 48px) 0 6px;}.apt-hero__label{color:var(--pt);font-weight:700;}.apt-hero__title{margin:8px 0 14px;line-height:1.22;}.apt-hero__desc{max-width:32em;line-height:1.7;}
.gs h2{font-size:1.5rem;letter-spacing:-.035em;margin:56px 0 12px;}.gs h3{font-size:1.14rem;margin:30px 0 10px;}
.gs p,.gs li{line-height:1.8;}
.pn{background:linear-gradient(140deg,rgba(255,255,255,.78),rgba(255,255,255,.44));-webkit-backdrop-filter:blur(20px) saturate(1.3);backdrop-filter:blur(20px) saturate(1.3);border:1px solid rgba(255,255,255,.9);border-radius:28px;box-shadow:0 24px 60px -20px rgba(38,58,120,.32);padding:28px 30px;margin:28px 0;}
.pl{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 28px;border:0;border-radius:99px;background:var(--pt);color:#fff;font:700 1.06rem inherit;font-family:inherit;font-size:1.06rem;font-weight:700;cursor:pointer;box-shadow:0 12px 26px -8px rgba(47,84,216,.55);transition:transform .25s,background .2s;}
.pl:hover{background:#2446c0;transform:translateY(-2px);}
.pl--g{background:rgba(255,255,255,.85);color:var(--ink);box-shadow:none;border:1.5px solid rgba(19,27,54,.16);}.pl--g:hover{background:#fff;color:var(--pt);}
.gs__r{display:flex;flex-wrap:wrap;gap:10px;}
.gs__s{display:flex;gap:4px 22px;flex-wrap:wrap;margin:0 0 20px;}
.gs__s button{border:0;border-bottom:2.5px solid transparent;background:none;min-height:44px;padding:0;font:600 1.06rem inherit;font-family:inherit;font-size:1.06rem;font-weight:600;color:#46506f;cursor:pointer;}
.gs__s button[aria-pressed=true]{color:var(--pt);border-color:var(--pt);font-weight:700;}
.ex{display:none;}.ex.on{display:block;}
.ex__h{position:sticky;top:var(--header-h);z-index:5;display:flex;align-items:center;gap:14px;padding:8px 14px;margin:0 -14px;border-radius:18px;background:rgba(246,248,253,.8);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);}
.ex__h b{font-size:1.5rem;font-variant-numeric:tabular-nums;letter-spacing:-.03em;}.ex__h b.low{color:#b3263a;}
.ex__h span{color:#46506f;font-weight:600;}.ex__h button{margin-left:auto;border:0;background:none;color:var(--pt);font:700 1rem inherit;font-family:inherit;font-size:1rem;font-weight:700;min-height:44px;cursor:pointer;}
.om{display:grid;grid-template-columns:repeat(auto-fill,minmax(34px,1fr));gap:6px;margin:14px 0 22px;}
.om button{height:34px;border-radius:99px;border:0;background:rgba(19,27,54,.08);color:#46506f;font-size:.9rem;font-weight:600;font-family:inherit;cursor:pointer;padding:0;}
.om button.f{background:var(--ink);color:#fff;}.om button.c{outline:2.5px solid var(--pt);outline-offset:1px;}
.gq__q{font-size:1.14rem;font-weight:600;line-height:1.75;white-space:pre-line;margin:0 0 14px;}
.gq table{width:100%;border-collapse:collapse;margin:4px 0 18px;font-size:1rem;font-variant-numeric:tabular-nums;}
.gq caption{text-align:left;font-size:.95rem;color:#46506f;padding:0 0 8px;}
.gq th,.gq td{padding:9px 8px;border-bottom:1px solid #d9e0ee;text-align:right;}.gq th:first-child,.gq td:first-child{text-align:left;}.gq th{border-bottom:1.5px solid var(--ink);font-weight:700;}
.gq ol{list-style:none;padding:0!important;margin:0;}
.gq li{padding:13px 6px;border-bottom:1px solid #dde3ef;display:flex;gap:12px;}
.gq li::before{content:counter(o);counter-increment:o;flex:none;width:28px;height:28px;border-radius:50%;border:1.5px solid #9aa5c2;display:flex;align-items:center;justify-content:center;font-size:.92rem;font-weight:700;color:#46506f;line-height:1;}
.gq ol{counter-reset:o;}
.ex .gq li{cursor:pointer;transition:color .15s;}.ex .gq li:hover{color:var(--pt);}
.ex .gq li.sel{color:var(--pt);font-weight:700;}.ex .gq li.sel::before{background:var(--pt);border-color:var(--pt);color:#fff;}
.ex .gq details{display:none;}
.ex__n{display:flex;justify-content:space-between;gap:10px;margin:22px 0 40px;}
.st-l .gq{padding:26px 0 18px;border-top:1px solid #dde3ef;}
.st-l .gq li{border:0;padding:5px 0;}
.gq details{margin-top:12px;}.gq summary{cursor:pointer;color:var(--pt);font-weight:700;}
.gq details p{margin:8px 0 0;color:#2e3755;}
.rs h2{margin-top:0;}
.rs__b{display:grid;grid-template-columns:92px 1fr auto;gap:12px;align-items:center;margin:10px 0;font-weight:600;}
.rs__b i{display:block;height:10px;border-radius:99px;background:rgba(19,27,54,.1);overflow:hidden;}.rs__b i u{display:block;height:100%;border-radius:99px;background:var(--ink);}
.rs__b.w i u{background:var(--pt);}.rs__b.w{color:var(--pt);}
.rs__n{font-size:3.4rem;font-weight:800;letter-spacing:-.05em;line-height:1.1;}
.rv{border-top:1px solid #dde3ef;padding:14px 0;}.rv summary{font-weight:600;cursor:pointer;}.rv .no{color:#b3263a;}.rv .ok{color:var(--pt);}
.tbl{width:100%;border-collapse:collapse;margin:14px 0;}.tbl th,.tbl td{padding:11px 8px;border-bottom:1px solid #d9e0ee;text-align:left;}.tbl th{border-bottom:1.5px solid var(--ink);}
@media (max-width:600px){.pn{padding:22px 18px;border-radius:24px;}.pl{width:100%;}.ex__n .pl{width:auto;flex:1;padding:0 14px;}.om{grid-template-columns:repeat(10,1fr);gap:5px;}.om button{height:30px;font-size:.84rem;}.gq th,.gq td{padding:8px 4px;font-size:.94rem;}}
</style>'''
hd=hd+'\n'.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in LD)+'\n'+CSSP+'\n'
b=t[t.find('</head>'):];top=b[:b.find('<main')];ft=b[b.find('<footer'):]
top=re.sub(r'<body[^>]*>','<body class="sl">',top)
# 하단: ncs 전용 스크립트 제거, 공통만 유지
ft_f=ft[:ft.find('</footer>')+9]
common=re.search(r'<script>\s*function toggleMenu\(\).*?</script>',open(S+'tests.html',encoding='utf-8').read(),re.S).group(0)
kk=re.search(r'<a href="https://open\.kakao\.com[^>]*id="kakaoFloat".*?</a>',open(S+'tests.html',encoding='utf-8').read(),re.S).group(0)
e=html.escape
def item(i,q):
    tb=''
    if 'tb' in q:
        x=q['tb'];tb=f'<table><caption>{e(x["c"])}, 가상 자료</caption><thead><tr>'+''.join(f'<th>{e(h)}</th>' for h in x['h'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{e(c)}</td>' for c in r)+'</tr>' for r in x['r'])+'</tbody></table>'
    return f'<article class="gq" data-s="{q["s"]}" data-t="{q["t"]}" data-a="{q["a"]}"><p class="gq__q">{e(q["q"],quote=False)}</p>{tb}<ol>'+''.join(f'<li><span>{e(o)}</span></li>' for o in q['o'])+f'</ol><details><summary>정답과 해설</summary><p><b>정답 {q["a"]+1}번.</b> {e(q["e"],quote=False)}</p></details></article>'
lst={s:''.join(item(i,q) for i,q in enumerate(Q) if q['s']==s) for s in('수리','추리')}
main=f'''<main><div class="container"><div class="apt-hero"><img class="sl__o" src="/assets/home/kv-watch.webp" width="300" height="300" alt=""><div class="apt-hero__label">삼성 직무적성검사 연습</div><h1 class="apt-hero__title">{H1}</h1><p class="apt-hero__desc">실제 시험과 같은 문항 수와 시간으로 풀고, 끝나면 유형별 점수와 해설이 바로 나옵니다. 가입 없이 무료입니다.</p></div>
<div class="gs">
<section class="pn" id="gsStart"><div class="gs__s" role="group" aria-label="풀 범위"><button type="button" data-r="전체" aria-pressed="true">전체 50문항</button><button type="button" data-r="수리" aria-pressed="false">수리 20문항</button><button type="button" data-r="추리" aria-pressed="false">추리 30문항</button></div><div class="gs__r"><button class="pl" type="button" data-m="1">타이머 켜고 시작</button><button class="pl pl--g" type="button" data-m="0">시간 없이 풀기</button></div><p style="margin:16px 0 0;color:#46506f">영역마다 30분입니다. 시간이 끝나면 다음 영역으로 넘어가고 돌아올 수 없습니다. 답은 이 기기 밖으로 나가지 않습니다.</p></section>
<section class="ex" id="gsExam" aria-live="off"><div class="ex__h"><b id="gsT">30:00</b><span id="gsP"></span><button type="button" id="gsEnd">제출</button></div><div class="om" id="gsO"></div><div id="gsQ"></div><div class="ex__n"><button class="pl pl--g" type="button" id="gsPrev">이전</button><button class="pl" type="button" id="gsNext">다음</button></div></section>
<section class="pn rs" id="gsRes" hidden></section>
<div id="gsInfo">
<h2>GSAT는 어떻게 구성되나요?</h2>
<p><strong>수리논리 20문항 30분, 추리 30문항 30분입니다.</strong> 문항당 수리는 90초, 추리는 60초꼴입니다. 수리는 자료해석이 대부분이고, 추리는 조건추리 비중이 가장 큽니다.</p>
<table class="tbl"><thead><tr><th>영역</th><th>주요 유형</th><th>이 모의고사</th></tr></thead><tbody><tr><td>수리논리</td><td>응용수리 약 2문항, 자료해석 약 18문항</td><td>응용수리 2, 자료해석 18</td></tr><tr><td>추리</td><td>명제, 조건추리, 도형추리, 도식추리, 단어유추, 논리추론</td><td>명제 5, 조건추리 15, 도식추리 6, 단어유추 4</td></tr></tbody></table>
<p>유형별 문항 수는 링커리어와 잡코리아가 정리한 응시 정보를 참고했고, 회차마다 달라질 수 있습니다. 이 모의고사에는 그림이 필요한 도형추리와 긴 지문을 읽는 논리추론이 없습니다. 그만큼 조건추리를 늘렸습니다.</p>
<h2>GSAT 시간은 어떻게 나눠 쓰나요?</h2>
<ul><li><b>수리:</b> 응용수리 2문항에 3분을 넘기지 않습니다. 남은 시간은 자료해석에 씁니다. 표 하나에 질문이 여러 개면 표를 한 번만 읽고 이어서 풉니다.</li><li><b>추리:</b> 명제와 단어유추를 먼저 끝냅니다. 조건추리는 1분 안에 표가 그려지지 않으면 표시하고 넘어갑니다.</li><li><b>계산:</b> 계산기를 쓸 수 없습니다. 보기 차이가 크면 어림셈으로 고르고, 차이가 작을 때만 끝까지 계산합니다.</li></ul>
<h2>언제부터 준비해야 하나요?</h2>
<p>2026년 상반기 삼성은 3월 10~17일에 지원서를 받고 4월 25~26일에 GSAT를 치렀습니다. 접수가 끝난 뒤 남는 시간은 한 달 남짓입니다. 2027년 일정은 <a href="/blog/hiring-schedule-2027-first-half">2027 상반기 공채 일정</a>에서 확인하세요. 유형이 아직 낯설다면 <a href="/aptitude">인적성검사 문제 100제</a>로 영역별 연습부터 하고, 삼성 전형은 <a href="/company/samsung">삼성전자 채용</a>에 정리했습니다.</p>
<h2>자주 묻는 질문</h2>
{''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)}
<section class="st-l"><h2>GSAT 수리논리 문제 20문항과 해설</h2><p>모의고사를 먼저 풀고 해설을 보는 순서를 권합니다. 정답은 접어 두었습니다.</p>{lst['수리']}<h2>GSAT 추리 문제 30문항과 해설</h2>{lst['추리']}</section>
</div></div></div></main>
'''
JS=r'''<script>
(function(){
var D=document,$=function(i){return D.getElementById(i);},src=[].slice.call(D.querySelectorAll('.st-l .gq')),range='전체',timed=1,secs=[],si=0,qs=[],cur=0,ans=[],used=[],left=0,tk=null,at=0;
function ev(n,p){try{gtag('event',n,p||{});}catch(e){}}
var rb=[].slice.call(D.querySelectorAll('.gs__s button'));
rb.forEach(function(b){b.onclick=function(){range=b.dataset.r;rb.forEach(function(x){x.setAttribute('aria-pressed',x===b);});};});
D.querySelectorAll('[data-m]').forEach(function(b){b.onclick=function(){timed=+b.dataset.m;start();};});
function start(){secs=range==='전체'?['수리','추리']:[range];si=0;ans=src.map(function(){return null;});used=src.map(function(){return 0;});ev('gsat_start',{range:range,timed:timed});
 $('gsStart').hidden=true;$('gsInfo').hidden=true;$('gsRes').hidden=true;$('gsExam').classList.add('on');sec();}
function sec(){qs=src.map(function(x,i){return i;}).filter(function(i){return src[i].dataset.s===secs[si];});cur=0;left=1800;clearInterval(tk);at=Date.now();
 var end=Date.now()+18e5;$('gsT').textContent=timed?'30:00':secs[si];$('gsT').className='';
 if(timed)tk=setInterval(function(){left=Math.max(0,Math.round((end-Date.now())/1000));$('gsT').textContent=('0'+Math.floor(left/60)).slice(-2)+':'+('0'+left%60).slice(-2);$('gsT').className=left<300?'low':'';if(!left)done();},500);
 $('gsO').innerHTML='';qs.forEach(function(q,k){var b=D.createElement('button');b.type='button';b.textContent=k+1;b.setAttribute('aria-label',(k+1)+'번으로 이동');b.onclick=function(){go(k);};$('gsO').appendChild(b);});draw();scrollTo(0,$('gsExam').offsetTop-80);}
function tick(){used[qs[cur]]+=(Date.now()-at)/1000;at=Date.now();}
function go(k){tick();cur=k;draw();}
function draw(){var i=qs[cur],c=src[i].cloneNode(true);$('gsQ').innerHTML='';$('gsQ').appendChild(c);
 [].slice.call(c.querySelectorAll('li')).forEach(function(l,k){l.tabIndex=0;l.setAttribute('role','radio');l.setAttribute('aria-checked',ans[i]===k);if(ans[i]===k)l.classList.add('sel');
  function pick(){ans[i]=k;draw();}l.onclick=pick;l.onkeydown=function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick();}};});
 $('gsP').textContent=(secs[si]==='수리'?'수리논리 ':'추리 ')+(cur+1)+' / '+qs.length;
 [].slice.call($('gsO').children).forEach(function(b,k){b.className=(ans[qs[k]]!==null?'f ':'')+(k===cur?'c':'');});
 $('gsPrev').style.visibility=cur?'visible':'hidden';$('gsNext').textContent=cur<qs.length-1?'다음':(si<secs.length-1?'추리로 넘어가기':'채점하기');}
$('gsPrev').onclick=function(){if(cur)go(cur-1);};
$('gsNext').onclick=function(){if(cur<qs.length-1){go(cur+1);scrollTo({top:$('gsExam').offsetTop-80,behavior:'auto'});}else done();};
$('gsEnd').onclick=done;
function done(){tick();clearInterval(tk);if(si<secs.length-1){si++;sec();return;}result();}
function esc(s){var d=D.createElement('i');d.textContent=s;return d.innerHTML;}
function result(){$('gsExam').classList.remove('on');var by={},ok=0,n=0,sum=0,rv='';
 src.forEach(function(x,i){if(secs.indexOf(x.dataset.s)<0)return;n++;sum+=used[i];var t=x.dataset.t,r=ans[i]===+x.dataset.a;by[t]=by[t]||{c:0,t:0,s:0};by[t].t++;by[t].s+=used[i];if(r){ok++;by[t].c++;}
  var li=x.querySelectorAll('li');rv+='<details class="rv"><summary>'+(x.dataset.s==='수리'?'수리 ':'추리 ')+(src.filter(function(y,k){return k<=i&&y.dataset.s===x.dataset.s;}).length)+'번 <span class="'+(r?'ok':'no')+'">'+(ans[i]===null?'안 풂':r?'정답':'오답')+'</span> <span style="color:#46506f;font-weight:400">'+t+', '+Math.round(used[i])+'초</span></summary><div class="gq"><p class="gq__q" style="margin-top:12px">'+esc(x.querySelector('.gq__q').textContent)+'</p>'+(x.querySelector('table')?x.querySelector('table').outerHTML:'')+'<p>'+(ans[i]!==null&&!r?'고른 답: '+esc(li[ans[i]].textContent)+'<br>':'')+x.querySelector('details p').innerHTML+'</p></div></details>';});
 var ks=Object.keys(by).sort(function(a,b){return by[a].c/by[a].t-by[b].c/by[b].t;}),w=ks.filter(function(k){return by[k].t>3;})[0]||ks[0];
 try{var rec=JSON.parse(localStorage.getItem('apt-rec')||'{}'),z=function(a){return a.reduce(function(m,k){if(by[k]){m.c+=by[k].c;m.t+=by[k].t;}return m;},{c:0,t:0});},j=z(['자료해석']),c=z(['명제','조건추리','도식추리']);if(j.t)rec['자료해석']=j;if(c.t)rec['추리']=c;localStorage.setItem('apt-rec',JSON.stringify(rec));localStorage.setItem('apt-exam','GSAT');}catch(e){}
 ev('gsat_complete',{score:ok,total:n,weak:w,timed:timed});
 $('gsRes').innerHTML='<h2>채점 결과</h2><p class="rs__n">'+ok+' / '+n+'</p><p style="margin:6px 0 20px;color:#46506f">한 문항에 평균 '+Math.round(sum/n)+'초를 썼습니다.'+(ok<n?' 정답률이 가장 낮은 유형은 <b style="color:var(--pt)">'+w+'</b>입니다.':' 모두 맞혔습니다.')+'</p>'+ks.map(function(k){return '<div class="rs__b'+(k===w&&ok<n?' w':'')+'"><span>'+k+'</span><i><u style="width:'+by[k].c/by[k].t*100+'%"></u></i><span>'+by[k].c+'/'+by[k].t+'</span></div>';}).join('')+'<h3 style="font-size:1.24rem;margin:34px 0 6px">약한 유형, 4주 동안 어떻게 메울까요</h3><p style="margin:0 0 16px">이번 결과가 인적성 약점 리포트에 반영됩니다. 4주 학습 계획과 겹치지 않는 추가 문제 40제, 시험 당일 시간 배분표가 들어 있습니다.</p><div class="gs__r"><a class="pl" href="/aptitude#aptDiag" id="gsBuy">내 약점 리포트 보기</a><button class="pl pl--g" type="button" id="gsAgain">다시 풀기</button></div><h3 style="font-size:1.24rem;margin:38px 0 10px">문항별 해설</h3>'+rv;
 $('gsRes').hidden=false;$('gsBuy').onclick=function(){ev('gsat_to_report',{weak:w});};$('gsAgain').onclick=function(){$('gsRes').hidden=true;$('gsStart').hidden=false;$('gsInfo').hidden=false;scrollTo(0,0);};scrollTo(0,$('gsRes').offsetTop-90);}
})();
</script>'''
out=hd+top+main+ft_f+'\n'+common+'\n'+kk+'\n'+JS+'\n</body>\n</html>\n'
assert out.count('<main')==1 and out.count('</head>')==1
open(S+'gsat.html','w',encoding='utf-8').write(out);print(len(out))
