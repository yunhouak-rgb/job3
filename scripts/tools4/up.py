import re,json,os
S='/home/claude/work/job3-site/tools/'
CSS='''<style id="t4">
main .tool-hero{padding:26px 0 4px!important;}
.t4 .nx{background:#eef2fc!important;border-color:#d5def5!important;}
.tool-seo h3{font-size:1.05rem!important;margin:20px 0 4px!important;}
.tool-seo li a,.tool-seo p a{color:var(--pt);text-decoration:underline;text-underline-offset:3px;}
.t4{border:1px solid #dfe5f0;border-radius:24px;background:rgba(255,255,255,.78);padding:26px 28px;margin:24px 0;}
.t4 h2{font-size:1.2rem;margin:0 0 12px;}
.tt{display:flex;flex-wrap:wrap;gap:4px 22px;margin-bottom:18px;}
.tt button{border:0;border-bottom:2.5px solid transparent;background:none;min-height:44px;padding:0;font-family:inherit;font-weight:600;font-size:1.02rem;color:#4b5571;cursor:pointer;}
.tt button[aria-selected=true]{color:var(--pt);border-color:var(--pt);}
.tp{display:none;}.tp.on{display:block;}
.t4 input[type=text],.t4 input[type=date],.t4 input[type=number]{height:50px;padding:0 16px;border:1.5px solid rgba(19,27,54,.18);border-radius:14px;background:#fff;font-family:inherit;font-weight:500;font-size:1.02rem;color:var(--ink);min-width:0;width:100%;}
.t4 input:focus,.t4 textarea:focus{outline:0;border-color:var(--pt);}
.t4 label{font-size:.95rem;font-weight:600;color:#4b5571;}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:12px;}.g2 label input{margin-top:6px;}
.ck{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:500!important;cursor:pointer;}.ck input{width:18px;height:18px;accent-color:#2f54d8;}
.lb{border:0;background:none;color:var(--pt);font-family:inherit;font-weight:600;font-size:1rem;min-height:44px;padding:0;cursor:pointer;margin-right:18px;}
.lb.x{color:#6b7590;font-weight:500;}
.big{font-size:2.6rem;font-weight:700;letter-spacing:-.04em;line-height:1.2;color:var(--pt);font-variant-numeric:tabular-nums;}
.rw{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid #e3e8f2;}.rw:last-child{border:0;}.rw span{color:#4b5571;}.rw b{font-variant-numeric:tabular-nums;text-align:right;}
.t4 textarea{width:100%;min-height:230px;border:1.5px solid rgba(19,27,54,.18);border-radius:18px;padding:16px 18px;font-family:inherit;font-weight:400;font-size:1.02rem;line-height:1.75;color:var(--ink);background:#fff;resize:vertical;}
.t4 table{width:100%;border-collapse:collapse;}.t4 th,.t4 td{text-align:left;padding:10px 6px;border-bottom:1px solid #e3e8f2;font-size:1rem;}.t4 th{border-bottom:1.5px solid var(--ink);}
.t4 td:last-child,.t4 th:last-child{text-align:right;font-variant-numeric:tabular-nums;font-weight:600;}
@media (max-width:600px){.t4{padding:20px 18px;}.g2{grid-template-columns:1fr;}.big{font-size:2.2rem;}}
</style>'''
def esc(x): return x
def load(n): return open(S+n+'.html',encoding='utf-8').read()
def save(n,s): open(S+n+'.html','w',encoding='utf-8').write(s)
def meta(s,title,desc,h1,sub,name,faq):
    s=re.sub(r'<title>[^<]*</title>',f'<title>{title} | 좋은 취업</title>',s,count=1)
    s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+desc,s,count=1)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+title,s,count=1)
    s=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+desc,s,count=1)
    s=re.sub(r'(<h1 class="tool-hero__title">).*?</h1>',lambda m:m.group(1)+h1+'</h1>',s,count=1,flags=re.S)
    s=re.sub(r'(<p class="tool-hero__desc">).*?</p>',lambda m:m.group(1)+sub+'</p>',s,count=1,flags=re.S)
    s=re.sub(r'(<nav class="breadcrumb".*?<span>›</span>)[^<]*(\s*</nav>)',lambda m:m.group(1)+name+m.group(2),s,count=1,flags=re.S)
    def ld(m):
        j=json.loads(m.group(1));t=j.get('@type')
        if t=='BreadcrumbList': j['itemListElement'][-1]['name']=name
        elif t=='FAQPage': j['mainEntity']=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]
        elif t in('SoftwareApplication','WebApplication'): j['name']=name;j['description']=desc
        else: return m.group(0)
        return '<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False)+'</script>'
    s=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,s,flags=re.S)
    if 'id="t4"' not in s: s=s.replace('</head>',CSS+'\n</head>',1)
    if '"FAQPage"' not in s: s=s.replace('</head>','<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False)+'</script>\n</head>',1)
    return s
def aside(s): 
    m=re.search(r'<aside class="fn.*?</aside>',s,re.S);return m.group(0) if m else ''
def body(s,new):
    """tool-hero 닫힌 뒤 ~ </main> 앞 본문을 새로 교체"""
    i=s.find('<p class="tool-hero__desc">');i=s.find('</div>',i)+6;j=s.find('</main>')
    return s[:i]+'\n'+new+'\n  </div>\n'+s[j:]
def faqh(f): return '<h2>자주 묻는 질문</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in f)
def cutfn(s,start,end_marker='\n}\n'):
    i=s.find(start)
    if i<0: return s
    j=s.find(end_marker,i)+len(end_marker);return s[:i]+s[j:]
LK=lambda a:'<p>'+' · '.join(f'<a href="{u}">{n}</a>' for u,n in a)+'</p>'

# ================= 디데이 =================
s=load('dday');A=aside(s)
F=[('D-1은 당일인가요, 하루 전인가요?','하루 전입니다. 당일이 D-day이고, 3월 10일이 목표일이면 3월 9일이 D-1, 3월 3일이 D-7입니다.'),
('며칠째는 첫날을 포함하나요?','사귄 날이나 입사한 날처럼 기념일을 셀 때는 보통 첫날을 1일째로 칩니다. 그래서 100일은 시작일에 99일을 더한 날입니다. 계산기에서 첫날 포함 여부를 바꿀 수 있습니다.'),
('평일 수에 공휴일도 빠지나요?','2026년 12월부터 2027년 12월까지는 공휴일과 대체공휴일을 뺀 값도 함께 보여 줍니다. 회사 창립기념일이나 임시공휴일은 반영되지 않습니다.'),
('저장한 디데이는 어디에 남나요?','지금 쓰는 브라우저에만 저장됩니다. 서버로 보내지 않으며, 방문 기록을 지우면 함께 사라집니다.')]
s=meta(s,'디데이 계산기 (D-day·날짜 계산·며칠째·평일 수)','목표일까지 며칠 남았는지, 며칠 뒤가 언제인지, 오늘이 며칠째인지 바로 계산합니다. 공휴일을 뺀 평일 수와 100일·1년 기념일도 함께 나옵니다.','디데이 계산기','남은 날짜, 며칠 뒤 날짜, 두 날짜 사이 일수, 기념일을 한 화면에서 계산합니다.','디데이 계산기',F)
KD=[('2027-01-01','신정'),('2027-01-12','한능검 82회 접수 시작'),('2027-02-07','설날'),('2027-02-13','한능검 82회 시험'),('2027-03-01','삼일절'),('2027-05-05','어린이날'),('2027-05-13','부처님오신날'),('2027-05-23','한능검 83회 시험'),('2027-06-06','현충일'),('2027-08-07','한능검 84회 시험'),('2027-08-15','광복절'),('2027-09-15','추석'),('2027-10-03','개천절'),('2027-10-09','한글날'),('2027-12-25','성탄절')]
new=f'''<div class="t4"><div class="tt" role="tablist"><button type="button" role="tab" aria-selected="true">디데이</button><button type="button" role="tab" aria-selected="false">며칠 뒤·전</button><button type="button" role="tab" aria-selected="false">두 날짜 사이</button><button type="button" role="tab" aria-selected="false">며칠째·기념일</button></div>
<div class="tp on"><div class="g2"><label>목표일<input type="date" id="aD"></label><label>이름 (선택)<input type="text" id="aN" maxlength="20" placeholder="예: 면접"></label></div><div id="aR" aria-live="polite"></div><button class="lb" type="button" id="aS">이 디데이 저장</button><div id="aL"></div></div>
<div class="tp"><div class="g2"><label>기준일<input type="date" id="bD"></label><label>며칠 (이전은 −)<input type="number" id="bN" value="100" inputmode="numeric"></label></div><label class="ck"><input type="checkbox" id="bI"> 기준일을 1일째로 셈</label><div id="bR" aria-live="polite"></div></div>
<div class="tp"><div class="g2"><label>시작일<input type="date" id="cA"></label><label>종료일<input type="date" id="cB"></label></div><label class="ck"><input type="checkbox" id="cI"> 시작일도 포함</label><div id="cR" aria-live="polite"></div></div>
<div class="tp"><div class="g2"><label>시작한 날<input type="date" id="dD"></label></div><label class="ck"><input type="checkbox" id="dI" checked> 첫날을 1일째로 셈</label><div id="dR" aria-live="polite"></div></div></div>
<div class="tool-seo"><h2>2027년 주요 날짜까지 며칠 남았나요?</h2><div class="t4" style="margin-top:0"><table><thead><tr><th>날짜</th><th>이름</th><th>남은 날</th></tr></thead><tbody id="kd">{''.join(f'<tr data-d="{d}"><td>{int(d[5:7])}월 {int(d[8:])}일</td><td>{n}</td><td></td></tr>' for d,n in KD)}</tbody></table></div>
<p>연휴와 대체공휴일은 <a href="/blog/public-holidays-2027">2027년 공휴일</a>, 시험 접수 기간은 <a href="/blog/korean-history-exam-2027">한국사능력검정시험 일정 2027</a>에 정리했습니다.</p>
<h2>디데이는 어떻게 세나요?</h2><p><strong>당일이 D-day, 하루 전이 D-1, 하루 뒤가 D+1입니다.</strong> 목표일에서 오늘을 빼면 남은 날이 됩니다. 이 계산기는 시각을 빼고 날짜만 비교하므로 밤 11시에 봐도 결과가 같습니다.</p>
<h2>100일은 왜 99일을 더하나요?</h2><p>첫날을 1일째로 세기 때문입니다. 1월 1일에 시작했다면 1월 2일이 2일째이고, 100일째는 4월 10일입니다. 반대로 "100일 뒤"는 100을 그대로 더한 4월 11일입니다. 기념일은 "며칠째", 마감이나 유효기간은 "며칠 뒤"로 계산하면 헷갈리지 않습니다.</p>
<h2>취업 준비에서 디데이를 쓸 때</h2><ul><li><strong>서류 마감:</strong> 마감 시각이 오후 6시인 공고도 있습니다. D-1에 제출을 끝내는 일정으로 잡으세요.</li><li><strong>인적성:</strong> 서류 결과를 보고 시작하면 늦습니다. <a href="/gsat">GSAT 모의고사</a>로 시험 구성부터 익혀 두세요.</li><li><strong>면접:</strong> 전날에는 새 질문을 찾기보다 <a href="/tools/timer">1분 자기소개</a>를 소리 내어 연습합니다.</li></ul>
{A}
{faqh(F)}</div>'''
s=body(s,new);s=cutfn(s,'function calcDday(){')
JS=r'''<script>
(function(){
var $=function(i){return document.getElementById(i);},W='일월화수목금토',DAY=864e5;
var H={'2026-12-25':1,'2027-01-01':1,'2027-02-06':1,'2027-02-07':1,'2027-02-08':1,'2027-02-09':1,'2027-03-01':1,'2027-05-03':1,'2027-05-05':1,'2027-05-13':1,'2027-07-19':1,'2027-08-16':1,'2027-09-14':1,'2027-09-15':1,'2027-09-16':1,'2027-10-04':1,'2027-10-11':1,'2027-12-27':1};
function P(v){if(!v)return null;var a=v.split('-');return Date.UTC(+a[0],a[1]-1,+a[2]);}
function I(t){return new Date(t).toISOString().slice(0,10);}
function T(){var n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate());}
function K(t){var d=new Date(t);return d.getUTCFullYear()+'년 '+(d.getUTCMonth()+1)+'월 '+d.getUTCDate()+'일 ('+W[d.getUTCDay()]+')';}
function wd(a,b){if(b-a>4000*DAY)return null;var n=0,h=0;for(var t=a+DAY;t<=b;t+=DAY){var w=new Date(t).getUTCDay();if(w%6){n++;if(H[I(t)])h++;}}return [n,h];}
function row(k,v){return '<div class="rw"><span>'+k+'</span><b>'+v+'</b></div>';}
function ymd(a,b){var x=new Date(a),y=new Date(b),m=(y.getUTCFullYear()-x.getUTCFullYear())*12+y.getUTCMonth()-x.getUTCMonth(),c;function add(n){var q=new Date(Date.UTC(x.getUTCFullYear(),x.getUTCMonth()+n,1)),l=new Date(Date.UTC(q.getUTCFullYear(),q.getUTCMonth()+1,0)).getUTCDate();return Date.UTC(q.getUTCFullYear(),q.getUTCMonth(),Math.min(x.getUTCDate(),l));}c=add(m);if(c>b){m--;c=add(m);}return [Math.floor(m/12),m%12,Math.round((b-c)/DAY)];}
function yt(r){return (r[0]?r[0]+'년 ':'')+(r[1]?r[1]+'개월 ':'')+(r[2]||!r[0]&&!r[1]?r[2]+'일':'');}
function lab(n){return n>0?'D-'+n:n<0?'D+'+(-n):'D-day';}
function A(){var t=P($('aD').value);if(t===null){$('aR').innerHTML='';return;}var n=Math.round((t-T())/DAY),h='<p class="big" style="margin:18px 0 0">'+lab(n)+'</p><p style="margin:2px 0 10px">'+K(t)+(n>0?'까지 '+n.toLocaleString()+'일 남았습니다.':n<0?'에서 '+(-n).toLocaleString()+'일 지났습니다.':'이 오늘입니다.')+'</p>';
 if(n){var a=Math.min(t,T()),b=Math.max(t,T()),w=wd(a,b);h+=row('기간',yt(ymd(a,b)));h+=row('주',Math.floor(Math.abs(n)/7)+'주 '+Math.abs(n)%7+'일');if(w){h+=row('평일 (토·일 제외)',w[0].toLocaleString()+'일');if(w[1])h+=row('평일 (공휴일도 제외)',(w[0]-w[1]).toLocaleString()+'일');}}$('aR').innerHTML=h;}
function B(){var t=P($('bD').value),n=parseInt($('bN').value,10);if(t===null||isNaN(n)||Math.abs(n)>1e6){$('bR').innerHTML='';return;}var k=$('bI').checked&&n>0?n-1:n,r=t+k*DAY;$('bR').innerHTML='<p class="big" style="margin:14px 0 0;font-size:1.9rem">'+K(r)+'</p><p style="margin:2px 0 0">'+K(t)+($('bI').checked&&n>0?'을 1일째로 셀 때 '+n.toLocaleString()+'일째':n<0?'의 '+(-n).toLocaleString()+'일 전':'의 '+n.toLocaleString()+'일 뒤')+'입니다. 오늘 기준 '+lab(Math.round((r-T())/DAY))+'.</p>';}
function C(){var a=P($('cA').value),b=P($('cB').value);if(a===null||b===null){$('cR').innerHTML='';return;}if(b<a){var z=a;a=b;b=z;}var i=$('cI').checked?1:0,n=Math.round((b-a)/DAY)+i,w=wd(a-(i?DAY:0),b);$('cR').innerHTML='<p class="big" style="margin:14px 0 6px">'+n.toLocaleString()+'일</p>'+row('기간',yt(ymd(a,b+i*DAY)))+row('주',Math.floor(n/7)+'주 '+n%7+'일')+(w?row('평일 (토·일 제외)',w[0].toLocaleString()+'일')+(w[1]?row('평일 (공휴일도 제외)',(w[0]-w[1]).toLocaleString()+'일'):''):'');}
function E(){var t=P($('dD').value);if(t===null){$('dR').innerHTML='';return;}var i=$('dI').checked?1:0,n=Math.round((T()-t)/DAY)+i,x=new Date(t),h='<p class="big" style="margin:14px 0 6px">'+(n>=i?n.toLocaleString()+'일째':'시작 전')+'</p>';
 [100,200,300,500,1000].forEach(function(k){var r=t+(k-i)*DAY;h+=row(k.toLocaleString()+'일',K(r)+' '+lab(Math.round((r-T())/DAY)));});[1,2,3].forEach(function(y){var r=Date.UTC(x.getUTCFullYear()+y,x.getUTCMonth(),x.getUTCDate());h+=row(y+'주년',K(r)+' '+lab(Math.round((r-T())/DAY)));});$('dR').innerHTML=h;}
var KEY='jb-dday';function get(){try{return JSON.parse(localStorage.getItem(KEY)||'[]');}catch(e){return [];}}function put(a){try{localStorage.setItem(KEY,JSON.stringify(a));}catch(e){}}
function L(){var a=get().sort(function(x,y){return x.d<y.d?-1:1;}),o=$('aL');o.innerHTML='';a.forEach(function(x){var r=document.createElement('div');r.className='rw';var s=document.createElement('span');s.textContent=(x.n||'목표일')+', '+K(P(x.d));var b=document.createElement('b');b.textContent=lab(Math.round((P(x.d)-T())/DAY))+' ';var q=document.createElement('button');q.type='button';q.className='lb x';q.style.margin='0 0 0 12px';q.textContent='삭제';q.onclick=function(){put(get().filter(function(y){return y.d!==x.d||y.n!==x.n;}));L();};b.appendChild(q);r.appendChild(s);r.appendChild(b);o.appendChild(r);});}
$('aS').onclick=function(){var v=$('aD').value;if(!v)return;var a=get(),n=$('aN').value.trim();if(!a.some(function(y){return y.d===v&&y.n===n;})){a.push({d:v,n:n});put(a.slice(-20));}L();try{gtag('event','dday_save');}catch(e){}};
var tb=[].slice.call(document.querySelectorAll('.tt button')),tp=[].slice.call(document.querySelectorAll('.tp'));tb.forEach(function(b,i){b.onclick=function(){tb.forEach(function(x,j){x.setAttribute('aria-selected',i===j);tp[j].classList.toggle('on',i===j);});try{gtag('event','dday_tab',{tab:i});}catch(e){}};});
['bD','cA','dD'].forEach(function(i){$(i).value=I(T());});$('aD').value='2027-03-04'>I(T())?'2027-03-04':I(T()+30*DAY);$('cB').value=I(T()+100*DAY);
[['aD',A],['bD',B],['bN',B],['bI',B],['cA',C],['cB',C],['cI',C],['dD',E],['dI',E]].forEach(function(x){$(x[0]).addEventListener('input',x[1]);});A();B();C();E();L();
[].forEach.call(document.querySelectorAll('#kd tr'),function(r){r.lastChild.textContent=lab(Math.round((P(r.dataset.d)-T())/DAY));});
window.__dd={wd:wd,P:P,ymd:ymd};
})();
</script>'''
i=s.rfind('</body>');s=s[:i]+JS+'\n'+s[i:];save('dday',s)

# ================= 글자수 =================
s=load('word-count');A=aside(s)
F=[('공백 포함과 공백 제외 중 무엇을 봐야 하나요?','지원서 입력란의 안내가 기준입니다. 표시가 없으면 공백 포함으로 맞추는 편이 안전합니다. 공백 포함으로 제한을 지키면 공백 제외 기준도 함께 지켜집니다.'),
('한글 한 글자는 몇 바이트인가요?','EUC-KR 계열로 세는 곳은 2바이트, UTF-8로 세는 곳은 3바이트입니다. 영문·숫자·띄어쓰기는 1바이트입니다. 1,000바이트 제한이면 한글만 쓸 때 각각 500자, 333자입니다.'),
('줄바꿈도 글자수에 들어가나요?','입력란에 따라 다릅니다. 줄바꿈을 1자로 세는 곳, 2바이트로 세는 곳, 세지 않는 곳이 있습니다. 제출 전에 지원서 화면의 숫자를 한 번 더 확인하세요.'),
('입력한 글이 저장되나요?','서버로 보내지 않습니다. 이 기기에 임시 저장을 켜면 지금 브라우저에만 남고, 끄거나 지우면 사라집니다.')]
s=meta(s,'글자수 세기 · 글자수 계산기 (공백 포함·제외, 바이트)','붙여 넣으면 공백 포함·제외 글자수와 바이트(2바이트·3바이트), 문장 수를 바로 셉니다. 제한 글자수를 넣으면 남은 글자와 채운 비율이 나옵니다.','글자수 세기','붙여 넣는 즉시 공백 포함·제외 글자수와 바이트를 셉니다. 쓴 내용은 서버로 보내지 않습니다.','글자수 세기',F)
new=f'''<div class="t4"><textarea id="wcInput" placeholder="여기에 글을 쓰거나 붙여 넣으세요" aria-label="글자수를 셀 글"></textarea>
<div style="display:flex;gap:44px;margin:14px 0 0"><div><p style="margin:0;color:#4b5571">공백 포함</p><p class="big" style="margin:0"><span id="charWith">0</span>자</p></div><div><p style="margin:0;color:#4b5571">공백 제외</p><p class="big" style="margin:0"><span id="charWithout">0</span>자</p></div></div>
<div style="margin:8px 0 14px"><div class="rw"><span>바이트 (한글 2바이트)</span><b id="b2">0</b></div><div class="rw"><span>바이트 (한글 3바이트, UTF-8)</span><b id="b3">0</b></div><div class="rw"><span>문장 · 줄</span><b id="sl">0 · 0</b></div></div>
<div class="g2"><label>제한 (비워 두면 표시 안 함)<input type="number" id="lim" inputmode="numeric" value="500"></label><label>제한 기준<select id="lu" class="tool-input" style="margin:6px 0 0;height:50px"><option value="c">공백 포함 글자</option><option value="n">공백 제외 글자</option><option value="b">바이트 (한글 2)</option><option value="u">바이트 (한글 3)</option></select></label></div>
<div id="lr" aria-live="polite" style="margin-top:12px"></div>
<button class="lb" type="button" id="wCopy">전체 복사</button><button class="lb" type="button" id="wSp">겹친 공백 정리</button><button class="lb x" type="button" id="wClr">지우기</button><label class="ck"><input type="checkbox" id="wSv"> 이 기기에 임시 저장</label>
<div id="wcNext"></div></div>
<div class="tool-seo"><h2>바이트는 어떻게 계산하나요?</h2><p><strong>한글은 2바이트 또는 3바이트, 영문·숫자·띄어쓰기는 1바이트입니다.</strong> 어느 쪽으로 세는지는 사이트마다 다르기 때문에 두 값을 함께 보여 줍니다.</p>
<div class="t4" style="margin-top:0"><table><thead><tr><th>제한</th><th>한글 2바이트</th><th>한글 3바이트</th></tr></thead><tbody><tr><td>500바이트</td><td>한글 250자</td><td>한글 166자</td></tr><tr><td>1,000바이트</td><td>한글 500자</td><td>한글 333자</td></tr><tr><td>2,000바이트</td><td>한글 1,000자</td><td>한글 666자</td></tr><tr><td>4,000바이트</td><td>한글 2,000자</td><td>한글 1,333자</td></tr></tbody></table></div><p>띄어쓰기 없이 한글만 쓴 경우의 최대 글자수입니다. 띄어쓰기는 1바이트라 실제로는 조금 더 들어갑니다.</p>
<h2>자소서는 글자수를 얼마나 채우나요?</h2><p>제한의 80~95%가 안전합니다. 500자 항목이면 400~475자, 1,000자 항목이면 800~950자입니다. 자세한 기준은 <a href="/blog/cover-letter-length">자소서 몇 자 써야 할까</a>에 있습니다.</p>
<h2>글자수가 넘칠 때 줄이는 순서</h2><ol><li>배경 설명을 두 문장 안으로 줄입니다.</li><li>"~할 수 있었습니다"를 "~했습니다"로 바꿉니다.</li><li>"매우, 정말, 다양한"처럼 빼도 뜻이 같은 말을 지웁니다.</li><li>그래도 넘치면 결과와 관계없는 사례 하나를 통째로 뺍니다.</li></ol>
{A}
{faqh(F)}
<h2>이어서 쓰는 도구</h2>{LK([('/tools/cover-letter-form','자기소개서 양식'),('/tools/keyword','상투어 분석'),('/tools/checklist','제출 전 자가진단'),('/cover-letter-examples','자소서 예시')])}</div>'''
s=body(s,new);s=cutfn(s,'function countText(){')
JS=r'''<script>
(function(){
var $=function(i){return document.getElementById(i);},t=$('wcInput'),KEY='jb-wc',sent=0;
function by(s,k){var n=0;for(var c of s){var p=c.codePointAt(0);n+=p<128?1:k===2?2:p<2048?2:p<65536?3:4;}return n;}
function go(){var v=t.value.replace(/\r/g,''),a=Array.from(v),c=a.length,n=a.filter(function(x){return !/\s/.test(x);}).length,b=by(v,2),u=by(v,3);
 $('charWith').textContent=c.toLocaleString();$('charWithout').textContent=n.toLocaleString();$('b2').textContent=b.toLocaleString();$('b3').textContent=u.toLocaleString();
 var se=v.split(/[.!?。]+(?:\s|$)|\n+/).filter(function(x){return x.trim();}).length;$('sl').textContent=se+' · '+(v?v.split('\n').length:0);
 var L=parseInt($('lim').value,10),k=$('lu').value,x={c:c,n:n,b:b,u:u}[k],un=k==='b'||k==='u'?'바이트':'자';
 if(L>0){var p=Math.round(x/L*100),o=x>L;$('lr').innerHTML='<div style="height:8px;border-radius:9px;background:rgba(19,27,54,.1);overflow:hidden"><div style="height:100%;border-radius:9px;width:'+Math.min(100,p)+'%;background:'+(o?'#b3263a':'#2f54d8')+'"></div></div><p style="margin:8px 0 6px;font-weight:600;color:'+(o?'#b3263a':'inherit')+'">'+(o?(x-L).toLocaleString()+un+' 넘었습니다':(L-x).toLocaleString()+un+' 남았습니다')+' ('+p+'%)</p>';}else $('lr').innerHTML='';
 if($('wcNext')&&typeof wcNext==='function')$('wcNext').innerHTML=wcNext(n);
 if($('wSv').checked)try{localStorage.setItem(KEY,t.value);}catch(e){}
 if(c>20&&!sent){sent=1;try{gtag('event','wc_use');}catch(e){}}}
t.oninput=go;$('lim').oninput=go;$('lu').onchange=go;
$('wCopy').onclick=function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText(t.value):Promise.reject()).then(function(){b.textContent='복사했습니다';},function(){t.select();b.textContent='선택했습니다. 복사하세요';});setTimeout(function(){b.textContent='전체 복사';},1800);};
$('wSp').onclick=function(){t.value=t.value.replace(/[ \t]{2,}/g,' ').replace(/ +\n/g,'\n').replace(/\n{3,}/g,'\n\n');go();};
$('wClr').onclick=function(){t.value='';try{localStorage.removeItem(KEY);}catch(e){}go();t.focus();};
$('wSv').onchange=function(){try{this.checked?localStorage.setItem(KEY,t.value):localStorage.removeItem(KEY);}catch(e){}};
try{var s=localStorage.getItem(KEY);if(s!==null){$('wSv').checked=true;t.value=s;}}catch(e){}go();
})();
</script>'''
i=s.rfind('</body>');s=s[:i]+JS+'\n'+s[i:];save('word-count',s)

# ================= 경력 =================
s=load('career-length');A=aside(s)
F=[('재직 중이면 어떻게 계산하나요?','"재직 중"을 누르면 오늘까지로 계산합니다. 지원서에 기준일이 따로 적혀 있으면 퇴사일 칸에 그 날짜를 넣으세요.'),
('경력 개월 수는 어떻게 합산하나요?','회사마다 년·개월·일을 구해 더하고, 30일을 1개월, 12개월을 1년으로 올립니다. 기관에 따라 총 재직일수를 365나 30으로 나누는 곳도 있어 두 값을 함께 보여 줍니다.'),
('기간이 겹치는 경력은 두 번 세나요?','대개 한 번만 인정됩니다. 겹친 기간 한 번만 계산을 켜 두면 겹친 날을 빼고 셉니다.'),
('근속기간도 이 계산기로 되나요?','됩니다. 입사일을 넣고 재직 중을 누르면 오늘까지의 근속기간이 나옵니다. 첫날과 마지막 날을 모두 포함합니다.')]
s=meta(s,'경력 계산기 · 근속기간 계산기 (여러 회사 합산, 재직 중)','입사일과 퇴사일을 넣으면 경력을 년·개월·일로 계산합니다. 여러 회사를 더하고 겹친 기간은 한 번만 셉니다. 재직 중이면 오늘까지 근속기간이 나옵니다.','경력 계산기 · 근속기간 계산기','입사일과 퇴사일만 넣으면 총 경력이 나옵니다. 여러 회사를 더할 수 있고, 재직 중이면 오늘까지 셉니다.','경력 계산기',F)
new=f'''<div class="t4"><div id="cr"></div><button class="lb" type="button" id="cAdd">회사 추가</button><label class="ck"><input type="checkbox" id="cOv" checked> 겹친 기간은 한 번만 계산</label><div id="resCar" aria-live="polite"></div></div>
<div class="tool-seo"><h2>경력은 어떻게 계산하나요?</h2><p><strong>입사일과 퇴사일을 모두 포함해 셉니다.</strong> 2024년 1월 1일에 입사해 12월 31일에 퇴사했다면 정확히 1년입니다. 그해는 윤년이라 재직일수는 366일입니다. 회사를 옮기는 사이의 공백은 더하지 않습니다.</p>
<h2>이력서에는 어떻게 적나요?</h2><ul><li><strong>반올림하지 않습니다.</strong> 2년 9개월을 3년으로 적으면 경력증명서와 대조할 때 바로 드러납니다.</li><li><strong>총 경력을 맨 위에 요약합니다.</strong> "총 경력 5년 4개월(3개사)"처럼 적으면 읽는 사람이 다시 계산하지 않아도 됩니다.</li><li><strong>짧은 경력도 확인됩니다.</strong> 4대보험 가입 이력에 남기 때문에 지원서가 전체 경력을 요구하면 빠뜨리지 않는 편이 안전합니다.</li></ul>
<h2>경력으로 인정되지 않을 수 있는 것</h2><ul><li><strong>인턴·계약직:</strong> 인정 여부가 공고마다 다릅니다.</li><li><strong>직무가 다른 경력:</strong> "관련 경력 3년"이면 같은 일을 한 기간만 셀 수 있습니다.</li><li><strong>프리랜서:</strong> 4대보험 기록이 없어 계약서나 원천징수영수증으로 증명합니다.</li></ul>
{A}
{faqh(F)}
<h2>함께 쓰는 도구</h2>{LK([('/tools/resume-builder','이력서 만들기'),('/tools/career-description','경력기술서'),('/tools/employment-certificate','재직·경력증명서 양식'),('/tools/severance','퇴직금 계산기'),('/tools/annual-leave','연차 계산기')])}</div>'''
s=body(s,new)
s=re.sub(r"var rowN=0;\nfunction d\(i\)\{return document\.getElementById\(i\);\}\n.*?function delRow\(n\)\{[^\n]*\}\n",'',s,flags=re.S)
s=cutfn(s,'function calcCar(){');s=s.replace('addRow();addRow();','')
JS=r'''<script>
(function(){
var $=function(i){return document.getElementById(i);},DAY=864e5,rows=[],sent=0;
function P(v){if(!v)return null;var a=v.split('-');return Date.UTC(+a[0],a[1]-1,+a[2]);}
function T(){var n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate());}
function I(t){return new Date(t).toISOString().slice(0,10);}
/* a일부터 b일까지(양쪽 포함) 년·개월·일 */
function ymd(a,b){b+=DAY;var x=new Date(a),y=new Date(b),m=(y.getUTCFullYear()-x.getUTCFullYear())*12+y.getUTCMonth()-x.getUTCMonth();function add(n){var q=new Date(Date.UTC(x.getUTCFullYear(),x.getUTCMonth()+n,1)),l=new Date(Date.UTC(q.getUTCFullYear(),q.getUTCMonth()+1,0)).getUTCDate();return Date.UTC(q.getUTCFullYear(),q.getUTCMonth(),Math.min(x.getUTCDate(),l));}if(add(m)>b)m--;return [Math.floor(m/12),m%12,Math.round((b-add(m))/DAY)];}
function tx(r){return ((r[0]?r[0]+'년 ':'')+(r[1]?r[1]+'개월 ':'')+(r[2]?r[2]+'일':'')).trim()||'0일';}
function sum(l){var y=0,m=0,d=0;l.forEach(function(r){y+=r[0];m+=r[1];d+=r[2];});m+=Math.floor(d/30);d%=30;y+=Math.floor(m/12);m%=12;return [y,m,d];}
function merge(l){l=l.slice().sort(function(a,b){return a[0]-b[0];});var o=[];l.forEach(function(x){var p=o[o.length-1];if(p&&x[0]<=p[1])p[1]=Math.max(p[1],x[1]);else o.push(x.slice());});return o;}
function add(){var w=document.createElement('div');w.style.cssText='padding:0 0 12px;margin-bottom:12px;border-bottom:1px solid #e3e8f2';w.innerHTML='<div class="g2"><label>입사일<input type="date" class="a"></label><label>퇴사일<input type="date" class="b"></label></div><div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap"><label class="ck"><input type="checkbox" class="n"> 재직 중 (오늘까지)</label><button type="button" class="lb x">삭제</button></div>';
 var r={w:w,a:w.querySelector('.a'),b:w.querySelector('.b'),n:w.querySelector('.n')};r.n.onchange=function(){r.b.disabled=r.n.checked;if(r.n.checked)r.b.value=I(T());go();};r.a.oninput=r.b.oninput=go;w.querySelector('.lb').onclick=function(){if(rows.length<2){r.a.value=r.b.value='';r.n.checked=false;r.b.disabled=false;}else{rows.splice(rows.indexOf(r),1);w.remove();}go();};rows.push(r);$('cr').appendChild(w);}
function row(k,v){return '<div class="rw"><span>'+k+'</span><b>'+v+'</b></div>';}
function go(){var l=[],bad=0;rows.forEach(function(r){var a=P(r.a.value),b=r.n.checked?T():P(r.b.value);if(a===null||b===null)return;if(b<a){bad=1;return;}l.push([a,b]);});
 if(!l.length){$('resCar').innerHTML=bad?'<p style="color:#b3263a;font-weight:600">퇴사일이 입사일보다 빠릅니다. 날짜를 확인하세요.</p>':'';return;}
 var u=$('cOv').checked?merge(l):l,s=sum(u.map(function(x){return ymd(x[0],x[1]);})),d=u.reduce(function(n,x){return n+Math.round((x[1]-x[0])/DAY)+1;},0),raw=l.reduce(function(n,x){return n+Math.round((x[1]-x[0])/DAY)+1;},0),mo=s[0]*12+s[1],line='총 경력 '+((s[0]?s[0]+'년 ':'')+(s[1]||!s[0]?s[1]+'개월':'')).trim()+(l.length>1?'('+l.length+'개사)':'');
 $('resCar').innerHTML='<p class="big" style="margin:12px 0 6px">'+tx(s)+'</p>'+row('개월로는',mo+'개월'+(s[2]?' '+s[2]+'일':''))+row('총 재직일수',d.toLocaleString()+'일')+row('재직일수 ÷ 365','약 '+(d/365).toFixed(2)+'년')+(raw>d?row('겹쳐서 뺀 기간',(raw-d).toLocaleString()+'일'):'')+(l.length>1?l.map(function(x,i){return row((i+1)+'번째 회사',tx(ymd(x[0],x[1])));}).join(''):'')+row('이력서 문구',line)+'<button type="button" class="lb" id="cCp">문구 복사</button>'+(bad?'<p style="color:#b3263a">퇴사일이 입사일보다 빠른 줄은 뺐습니다.</p>':'')+(typeof carNext==='function'?carNext(d,l.length):'');
 $('cCp').onclick=function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText(line):Promise.reject()).then(function(){b.textContent='복사했습니다';},function(){b.textContent=line;});};
 if(!sent){sent=1;try{gtag('event','tool_calc',{tool:'career-length'});}catch(e){}}}
$('cAdd').onclick=function(){add();};$('cOv').onchange=go;add();window.__cr={ymd:ymd,sum:sum,merge:merge,P:P};
})();
</script>'''
i=s.rfind('</body>');s=s[:i]+JS+'\n'+s[i:];save('career-length',s)

# ================= 경위서 =================
s=load('incident-report')
F=[('경위서와 시말서는 같은 건가요?','비슷하게 쓰이지만 보통 경위서는 사실 경위를 보고하는 문서이고, 시말서는 여기에 책임과 재발 방지 다짐을 더한 문서입니다. 회사가 요청한 문서 이름과 사내 양식을 먼저 확인하세요.'),
('경위서는 몇 줄이나 써야 하나요?','정해진 분량은 없습니다. 언제, 무엇이, 어떤 순서로 일어났는지 5~8문장이면 대부분 충분합니다. 길이보다 시각과 순서가 정확한지가 중요합니다.'),
('사실과 다른 내용을 쓰라고 하면 어떻게 하나요?','서명한 문서는 기록으로 남으므로 사실과 다른 내용은 쓰지 않는 것이 좋습니다. 사실 관계만 적고, 이견이 있는 부분은 따로 의견을 남기세요.'),
('한글(hwp) 파일로 받을 수 있나요?','워드 파일로 내려받은 뒤 한글 프로그램에서 열어 hwp로 다시 저장하면 됩니다.')]
s=meta(s,'경위서 양식·시말서 양식 무료 (작성 예시 4가지·워드·PDF)','경위서와 시말서를 예시에서 골라 바로 고쳐 쓰고 워드나 PDF로 저장합니다. 지각, 업무 실수, 물품 파손, 고객 민원 예시가 들어 있습니다.','경위서·시말서 양식','예시를 하나 누르면 내용이 채워집니다. 내 상황에 맞게 고친 뒤 워드나 PDF로 저장하세요.','경위서·시말서 양식',F)
s=s.replace('경위서·시말서 양식 양식','경위서·시말서 양식')
EX=[('지각',dict(eWhen='2027년 1월 11일 09시 40분',eWhere='본사 3층 사무실',eTitle='출근 지각',eBody='1월 11일 출근 시각은 09시 00분이었습니다.\n08시 20분에 지하철을 탔으나 열차 지연으로 08시 50분에 환승역에 멈춰 있었습니다.\n08시 55분에 팀장에게 메시지로 늦는다고 알렸고, 09시 40분에 사무실에 도착했습니다.',eCause='도착 예정 시각과 출근 시각 사이에 여유가 10분뿐이어서 열차 지연에 대응하지 못했습니다.',eResult='09시 30분 주간 회의에 참석하지 못했습니다. 회의 내용은 10시에 회의록으로 확인했습니다.',ePlan='30분 일찍 도착하는 열차로 바꿉니다. 지연이 생기면 출근 시각 전에 전화로 먼저 보고합니다.')),
('업무 실수',dict(eWhen='2027년 1월 11일 15시경',eWhere='본사 영업팀',eTitle='견적서 금액 오기재 발송',eBody='1월 11일 15시에 거래처에 견적서를 이메일로 보냈습니다.\n15시 30분에 단가가 이전 견적의 금액으로 적힌 것을 발견했습니다.\n15시 35분에 팀장에게 보고했고, 15시 50분에 거래처에 전화로 설명한 뒤 수정본을 다시 보냈습니다.',eCause='이전 견적서를 복사해 작성하면서 단가를 바꾸지 않았고, 보내기 전에 원본과 대조하지 않았습니다.',eResult='거래처가 수정본을 확인했고 계약 금액에는 영향이 없었습니다.',ePlan='견적서는 빈 양식에서 새로 작성합니다. 금액이 있는 문서는 보내기 전에 동료 한 명이 확인하도록 합니다.')),
('물품 파손',dict(eWhen='2027년 1월 11일 11시 10분경',eWhere='2층 회의실',eTitle='회의실 노트북 파손',eBody='1월 11일 11시 10분에 회의 준비를 위해 공용 노트북을 옮겼습니다.\n전원선이 의자에 걸린 상태에서 당겨져 노트북이 바닥에 떨어졌습니다.\n11시 15분에 화면이 켜지지 않는 것을 확인하고 총무팀에 알렸습니다.',eCause='전원선을 분리하지 않고 옮겼습니다.',eResult='화면이 파손되어 수리를 맡겼습니다. 회의는 다른 노트북으로 진행했습니다.',ePlan='공용 장비를 옮길 때는 선을 모두 분리하고 두 손으로 옮깁니다. 회의실 전원선 위치를 벽 쪽으로 바꿀 것을 총무팀에 요청했습니다.')),
('고객 민원',dict(eWhen='2027년 1월 11일 14시경',eWhere='고객 상담 창구',eTitle='상담 안내 오류로 인한 고객 민원',eBody='1월 11일 14시에 환불 문의를 상담했습니다.\n환불 가능 기간을 14일로 안내했으나, 해당 상품은 7일이었습니다.\n16시에 고객이 환불을 신청했다가 거절되어 민원을 접수했습니다.',eCause='상품별 환불 기간이 다르다는 점을 확인하지 않고 일반 기준으로 안내했습니다.',eResult='16시 30분에 고객에게 전화로 사과하고, 팀장 승인을 받아 환불을 처리했습니다.',ePlan='환불 문의는 상품 정보 화면을 연 뒤 안내합니다. 기간이 다른 상품 목록을 상담 창구에 붙여 두겠습니다.'))]
if 'id="exs"' not in s:
    i=s.find('<div class="tab-bar"')
    s=s[:i]+'<div id="exs" style="margin:0 0 14px"><p style="margin:0 0 2px;font-weight:600">예시로 채우기</p>'+''.join(f'<button type="button" class="lb" data-x="{k}">{n}</button>' for k,(n,_) in enumerate(EX))+'<p style="margin:0;color:#4b5571;font-size:.95rem">가상의 예시입니다. 날짜와 내용을 실제 사실로 바꾸세요.</p></div>\n    '+s[i:]
    JS='<script>\n(function(){var X='+json.dumps([e for _,e in EX],ensure_ascii=False)+";[].forEach.call(document.querySelectorAll('#exs button'),function(b){b.onclick=function(){var x=X[+b.dataset.x],f=['eWhen','eWhere','eTitle','eBody','eCause','eResult','ePlan'];if(f.some(function(k){var e=document.getElementById(k);return e.value&&!e.dataset.ex;})&&!window.confirm('쓴 내용을 예시로 바꿉니다. 계속할까요?'))return;f.forEach(function(k){var e=document.getElementById(k);e.value=x[k];e.dataset.ex='1';e.oninput=function(){delete e.dataset.ex;render();};});render();try{gtag('event','doc_example',{ex:b.textContent});}catch(e){}};});})();\n</script>"
    i=s.rfind('</body>');s=s[:i]+JS+'\n'+s[i:]
# 본문: 예시 글(검색용) + FAQ 갱신
i=s.find('<h2>자주 묻는 질문</h2>');j=s.find('</div>',i)
if i>0 and 'id="exw"' not in s:
    s=s[:i]+'<h2 id="exw">경위서 예시: 이렇게 고쳐 쓰세요</h2>'+''.join(f'<h3>{n}</h3><p><b>경위</b> '+e['eBody'].replace('\n',' ')+f'</p><p><b>원인</b> {e["eCause"]}</p><p><b>재발 방지</b> {e["ePlan"]}</p>' for n,e in EX)+faqh(F)+s[j:]
save('incident-report',s)
