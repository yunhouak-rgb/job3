#!/usr/bin/env python3
"""자소서 첨삭·비대면 모의면접 판매 페이지(/coaching) 생성. 상품·가격은 ITEMS만 고치고 저장소 루트에서 다시 실행한다."""
import re,json,html
ITEMS=[ # id, 분류, 이름, 한 줄, 포함, 가격, 따로 살 때
('r1','서면','자소서 문항 하나 첨삭','제일 막히는 문항 하나만 봅니다.','1,000자 이내 · 고칠 점과 이유 · 고친 예시 문장',29000,0),
('r2','서면','자소서 전체 첨삭','문항끼리 겹치거나 어긋나는 곳까지 봅니다.','4문항, 4,000자까지 · 문항별 첨삭 · 종합 의견 · 수정본 다시 보기 1회',59000,0),
('r3','서면','이력서·경력기술서 첨삭','한 일을 성과로 읽히게 바꿉니다.','경력 5건까지 · 순서와 분량 정리 · 고친 예시 문장',59000,0),
('r4','서면','면접 답변 첨삭','준비한 답변을 글로 보내면 고쳐 드립니다.','1분 자기소개 포함 답변 5개 · 꼬리 질문 5개',39000,0),
('v1','화상','비대면 모의면접 50분','실제 면접처럼 묻고, 바로 고칠 점을 말합니다.','실전 30분 + 피드백 20분 · 내 자소서 기반 질문 · 끝난 뒤 정리본',89000,0),
('v2','화상','1분 자기소개 집중 25분','첫 1분만 여러 번 고쳐 말해 봅니다.','대본 다듬기 · 말하기 연습 · 완성 대본',39000,0),
('v3','화상','이직 상담 30분','옮길지, 언제 말할지, 연봉은 얼마를 부를지 정리합니다.','상황 정리 · 할 일 순서 · 요약 메모 (법률 상담은 아닙니다)',49000,0),
('b1','묶음','서류부터 면접까지','자소서로 시작해 모의면접으로 마칩니다.','자소서 전체 첨삭 + 면접 답변 첨삭 + 모의면접 50분',159000,187000),
('b2','묶음','최종면접 묶음','한 번 해 보고, 고쳐서 한 번 더 합니다.','면접 답변 첨삭 + 모의면접 50분 2회',189000,217000),
]
FAQ=[('모의면접은 어떻게 하나요?','화상으로 1:1 진행합니다. 신청할 때 가능한 시간을 적으면 메일로 시간을 맞추고 접속 링크를 보냅니다. 카메라와 마이크가 되는 기기만 있으면 됩니다.'),
('첨삭은 얼마나 걸리나요?','결제하고 자료를 보낸 뒤 영업일 3일 안에 보냅니다. 마감이 더 급하면 신청할 때 날짜를 적어 주세요. 맞출 수 없는 일정이면 결제 전에 알려 드립니다.'),
('대신 써 주나요?','아니요. 내 경험을 바탕으로 고칠 곳과 예시 문장을 드립니다. 없는 경험이나 숫자를 만들어 넣지 않습니다.'),
('합격을 보장하나요?','보장하지 않습니다. 합격 여부는 회사 사정과 경쟁에 따라 달라집니다. 읽는 쪽에서 걸리는 부분을 줄이는 일을 합니다.'),
('환불은 어떻게 되나요?','첨삭을 시작하기 전이면 전액 환불합니다. 화상은 24시간 전까지 취소하거나 시간을 바꿀 수 있습니다. 시작한 뒤에는 진행한 만큼 빼고 환불하고, 받은 결과가 안내한 구성과 다르면 다시 해 드리거나 환불합니다.')]
won=lambda n:f'{n:,}원'
def rows(g):
    o=''
    for i,c,n,d,inc,p,alone in ITEMS:
        if c!=g: continue
        o+=f'<li><div class="ci"><h3>{n}</h3><p>{d}</p><p class="inc">{inc}</p></div><div class="cp"><b>{won(p)}</b>'+(f'<small>따로 하면 {won(alone)}</small>' if alone else '')+f'<button type="button" data-pick="{i}">고르기</button></div></li>'
    return o
CSS='''<style id="ch">
.ch{max-width:820px;margin:0 auto;padding:0 0 70px;color:var(--ink)}
.ch h1{font-size:clamp(1.7rem,4.6vw,2.4rem);line-height:1.32;letter-spacing:-.035em;font-weight:700;margin:26px 0 12px;word-break:keep-all}
.ch .ld{font-size:1.06rem;line-height:1.75;color:#4b5571;margin:0 0 24px;word-break:keep-all}
.ch h2{font-size:1.32rem;line-height:1.45;letter-spacing:-.025em;margin:52px 0 14px;word-break:keep-all}
.sit{display:flex;flex-wrap:wrap;gap:8px}.sit button{min-height:46px;padding:0 18px;border:1px solid #cfd8ec;border-radius:99px;background:rgba(255,255,255,.8);font-family:inherit;font-weight:600;font-size:1rem;color:var(--ink);cursor:pointer}
.sit button[aria-pressed=true]{border-color:#2f54d8;background:#2f54d8;color:#fff}
.rec{margin:14px 0 0;padding:20px 22px;border-radius:20px;background:#eaf0fd;line-height:1.7}.rec b{font-size:1.12rem}.rec p{margin:4px 0 12px;color:#3b4664}
.go{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border:0;border-radius:14px;background:#2f54d8;color:#fff!important;font-family:inherit;font-weight:600;font-size:1.04rem;cursor:pointer;text-decoration:none!important}
.go:disabled{opacity:.6;cursor:wait}
.ls{list-style:none;margin:0;padding:0;border-top:1.5px solid var(--ink)}.ls li{display:flex;gap:22px;justify-content:space-between;align-items:center;padding:20px 2px;border-bottom:1px solid #dfe5f0}
.ls li.on{background:linear-gradient(90deg,rgba(47,84,216,.07),transparent)}
.ls h3{font-size:1.1rem;margin:0 0 3px;letter-spacing:-.02em}.ls p{margin:0;line-height:1.6;color:#3b4664;word-break:keep-all}.ls .inc{color:#66708c;font-size:.94rem;margin-top:3px}
.cp{flex:0 0 auto;text-align:right;display:flex;flex-direction:column;align-items:flex-end;gap:2px}.cp b{font-size:1.18rem;font-variant-numeric:tabular-nums;white-space:nowrap}.cp small{color:#66708c;font-size:.86rem;white-space:nowrap}
.cp button{margin-top:6px;min-height:42px;padding:0 20px;border:1.5px solid #2f54d8;border-radius:12px;background:#fff;color:#2445b4;font-family:inherit;font-weight:600;font-size:.98rem;cursor:pointer}
.on .cp button{background:#2f54d8;color:#fff}
.ex{display:grid;grid-template-columns:1fr 1fr;gap:26px}.ex div{line-height:1.8}.ex small{display:block;font-size:.92rem;font-weight:600;color:#66708c;margin-bottom:4px}.ex div+div small{color:#2445b4}.ex p{margin:0;word-break:keep-all}.ex mark{background:#dfe8ff;color:inherit;padding:0 2px}
.why{margin:16px 0 0;color:#4b5571;line-height:1.75}
.st{counter-reset:s;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.st li{counter-increment:s;line-height:1.6;color:#4b5571}.st li:before{content:counter(s);display:block;font-weight:700;font-size:1.3rem;color:#2f54d8}.st b{display:block;color:var(--ink)}
.fm{margin:16px 0 0;padding:26px 28px;border-radius:24px;border:1px solid #dfe5f0;background:rgba(255,255,255,.85)}
.fm label{display:block;margin:0 0 16px;font-weight:600;font-size:.97rem}.fm label i{font-style:normal;font-weight:500;color:#66708c}
.fm input[type=email],.fm input[type=text],.fm select,.fm textarea{display:block;width:100%;margin-top:6px;min-height:50px;padding:0 16px;border:1.5px solid rgba(19,27,54,.18);border-radius:14px;background:#fff;font-family:inherit;font-size:1.02rem;color:var(--ink)}
.fm textarea{min-height:96px;padding:13px 16px;line-height:1.6;resize:vertical}.fm :focus{outline:0;border-color:#2f54d8}
.fm .ag{display:flex;gap:10px;align-items:flex-start;font-weight:500;color:#4b5571;font-size:.94rem;line-height:1.6}.fm .ag input{flex:0 0 auto;width:19px;height:19px;margin:3px 0 0;accent-color:#2f54d8}.fm .ag a{color:#2445b4;text-decoration:underline}
.sm{display:flex;justify-content:space-between;gap:14px;align-items:baseline;margin:0 0 18px;padding:0 0 14px;border-bottom:1px solid #dfe5f0}.sm b{font-size:1.24rem;color:#2445b4;white-space:nowrap;font-variant-numeric:tabular-nums}
.er{margin:12px 0 0;color:#b3261e;font-weight:600;line-height:1.6}.er a{color:#2445b4;text-decoration:underline}.nt{color:#66708c;font-size:.94rem;line-height:1.7;margin:12px 0 0}
.fq h3{font-size:1.05rem;margin:20px 0 4px}.fq p{margin:0;line-height:1.75;color:#4b5571;word-break:keep-all}
@media(max-width:640px){.ls li{align-items:flex-start;flex-direction:column;gap:10px}.cp{width:100%;flex-direction:row;align-items:center;gap:10px}.cp button{margin:0 0 0 auto}.ex{grid-template-columns:1fr;gap:18px}.st{grid-template-columns:1fr 1fr}.fm{padding:20px 18px}}
</style>'''
SIT=[('서류를 써야 합니다','r2','제출 전에 문항 전체를 한 번에 보는 게 낫습니다. 문항끼리 같은 경험이 겹치는 경우가 많습니다.'),
('서류에서 계속 떨어집니다','r1','먼저 문항 하나만 맡겨 보세요. 무엇이 걸리는지 알면 나머지는 직접 고칠 수 있습니다.'),
('면접이 잡혔습니다','v1','글로 준비한 답과 입에서 나오는 답은 다릅니다. 소리 내어 한 번 해 보는 쪽이 빠릅니다.'),
('최종면접이 남았습니다','b2','한 번 하고 끝내지 말고, 고친 답으로 다시 한번 해 보세요.'),
('이직을 고민합니다','v3','옮길지 말지부터 정리하고, 필요하면 경력기술서로 넘어갑니다.')]
T='자소서 첨삭·비대면 모의면접 (문항 하나 29,000원부터)'
D='자소서 문항 하나부터 전체 첨삭, 경력기술서, 1:1 화상 모의면접까지 필요한 만큼만 고릅니다. 먼저 신청하고 일정이 맞으면 결제합니다.'
def main():
    s=open('tools/embed.html').read()
    s=re.sub(r'<title>.*?</title>',f'<title>{T} | 좋은 취업</title>',s)
    s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+D,s);s=re.sub(r'(<meta name="keywords" content=")[^"]*',lambda m:m[1]+'자소서첨삭, 모의면접, 비대면 모의면접, 경력기술서 첨삭, 면접 코칭',s)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+T,s);s=s.replace('https://jobok.co.kr/tools/embed','https://jobok.co.kr/coaching')
    s=re.sub(r'\s*<script type="application/ld\+json">.*?</script>','',s,flags=re.S);s=re.sub(r'\s*<script async src="https://pagead2[^>]*>\s*</script>','',s,flags=re.S)
    ld=[{"@context":"https://schema.org","@type":"Service","name":"자소서 첨삭·비대면 모의면접","serviceType":"자소서 첨삭, 모의면접","url":"https://jobok.co.kr/coaching","description":D,"areaServed":"KR","provider":{"@type":"Organization","name":"좋은 취업","url":"https://jobok.co.kr/"},"hasOfferCatalog":{"@type":"OfferCatalog","name":"상품","itemListElement":[{"@type":"Offer","price":str(p),"priceCurrency":"KRW","itemOffered":{"@type":"Service","name":n}} for _,_,n,_,_,p,_ in ITEMS]}},
     {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"홈","item":"https://jobok.co.kr/"},{"@type":"ListItem","position":2,"name":"자소서 첨삭·모의면접","item":"https://jobok.co.kr/coaching"}]},
     {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    lds=''.join('\n  <script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)
    s=re.sub(r'<style id="t4">.*?</style>\s*<style id="t5">.*?</style>',lambda m:CSS,s,flags=re.S);s=s.replace('</head>',lds.strip()+'\n</head>',1)
    opts=''.join(f'<optgroup label="{ {"서면":"글로 받는 첨삭","화상":"화상 1:1","묶음":"묶음"}[g] }">'+''.join(f'<option value="{i}">{n} · {won(p)}</option>' for i,c,n,_,_,p,_ in ITEMS if c==g)+'</optgroup>' for g in('서면','화상','묶음'))
    m=f'''<main>
  <div class="container"><div class="ch">
    <nav class="breadcrumb" style="padding-top:calc(var(--header-h) + 16px);"><a href="/">홈</a><span>›</span>자소서 첨삭·모의면접</nav>
    <h1>자소서 첨삭과 비대면 모의면접</h1>
    <p class="ld">서류를 읽고 면접에서 묻는 쪽의 눈으로 봅니다. 문항 하나부터 필요한 만큼만 고르세요. 신청만으로는 결제되지 않습니다.</p>
    <h2 style="margin-top:0">지금 어떤 상황인가요?</h2>
    <div class="sit" id="sit">{''.join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}" data-s="{k}">{t}</button>' for k,(t,_,_) in enumerate(SIT))}</div>
    <div class="rec" id="rec" aria-live="polite"></div>
    <h2>첨삭하면 이렇게 바뀝니다</h2>
    <div class="ex"><div><small>고치기 전</small><p>동아리 회장으로서 소통을 통해 갈등을 해결하고 행사를 성공적으로 마쳤습니다.</p></div>
    <div><small>고친 뒤</small><p>행사 2주 전 <mark>역할이 겹쳐 준비가 멈췄습니다.</mark> 할 일을 표로 나눠 <mark>담당자를 한 명씩 정했고,</mark> 예정한 날에 행사를 열었습니다.</p></div></div>
    <p class="why">‘소통’과 ‘성공적으로’는 누구나 쓰는 말이라 남지 않습니다. 무엇이 문제였고 내가 무엇을 했는지로 바꿉니다. 위 문장은 설명을 위해 만든 예시입니다.</p>
    <h2 id="r">글로 받는 첨삭</h2><ul class="ls">{rows('서면')}</ul>
    <h2 id="v">화상으로 1:1</h2><ul class="ls">{rows('화상')}</ul>
    <h2 id="b">묶어서 준비하기</h2><ul class="ls">{rows('묶음')}</ul>
    <h2>신청하면 이렇게 진행됩니다</h2>
    <ol class="st"><li><b>신청</b>아래에 상황을 적습니다</li><li><b>일정 안내</b>2일 안에 메일로 일정과 결제 방법을 보냅니다</li><li><b>결제·자료 전달</b>결제한 뒤 자소서나 공고를 메일로 보냅니다</li><li><b>첨삭 또는 화상</b>첨삭본은 영업일 3일 안, 화상은 정한 시간에</li></ol>
    <h2 id="apply">신청하기</h2>
    <form class="fm" id="fm" novalidate>
      <label>상품<select id="cI">{opts}</select></label>
      <div class="sm"><span id="cN"></span><b id="cP"></b></div>
      <label>받을 이메일<input type="email" id="cE" autocomplete="email" placeholder="name@example.com"></label>
      <label>지원하는 직무·회사 <i>(선택)</i><input type="text" id="cT" maxlength="120" placeholder="예: 식품 회사 영업관리"></label>
      <label>마감일이나 면접일 <i>(선택)</i><input type="text" id="cD" maxlength="60" placeholder="예: 1월 15일 서류 마감"></label>
      <label id="cHw">가능한 시간 <i>(화상일 때)</i><input type="text" id="cH" maxlength="120" placeholder="예: 평일 저녁 8시 이후, 토요일 오전"></label>
      <label>가장 고민되는 점 <i>(선택)</i><textarea id="cW" maxlength="500" placeholder="예: 지원동기가 어느 회사에나 통하는 말처럼 보입니다"></textarea></label>
      <label class="ag"><input type="checkbox" id="cA"><span>이메일과 입력한 내용을 일정·결제 안내와 첨삭·상담에 쓰는 데 동의합니다. 끝난 뒤 6개월 보관하고, 결제하지 않으면 안내 1회 후 30일 안에 지웁니다. <a href="/privacy#pv-coaching" target="_blank">자세히</a></span></label>
      <button class="go" id="cB" type="submit">신청 보내기</button>
      <p class="er" id="cM" role="alert"></p>
      <p class="nt">자소서 원문은 여기에 붙이지 마세요. 일정이 정해진 뒤 메일로 받습니다.</p>
    </form>
    <h2>누가 하나요?</h2>
    <p class="why" style="margin:0">좋은 취업의 글과 도구를 만든 운영자가 합니다. 기업에서 인재 교육을 맡아 왔고, 대학 취업 프로그램에서 자소서 첨삭과 강의를 했습니다. 모의면접과 상담도 직접 화상으로 진행합니다.</p>
    <h2>자주 묻는 질문</h2>
    <div class="fq">{''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)}</div>
    <p class="nt" style="margin-top:34px">혼자 먼저 해 보고 싶다면: <a href="/blog/cover-letter-correction" style="color:#2445b4;text-decoration:underline">자소서 첨삭 직접 하는 법</a> · <a href="/tools/checklist" style="color:#2445b4;text-decoration:underline">제출 전 자가진단</a> · <a href="/daily-question" style="color:#2445b4;text-decoration:underline">면접 예상 질문 100개</a></p>
  </div></div>
</main>'''
    s=re.sub(r'<main>.*?</main>',lambda x:m,s,flags=re.S)
    a=s.index('function nxBox(');b=s.index('</script>',a);s=s[:a].rstrip()+'\n'+s[b:]
    c=s.rindex('<script>\n(function(){');e=s.index('</script>',c)+9
    js='''<script>
(function(){
var I=%s,S=%s,U='https://script.google.com/macros/s/AKfycbzzQYHUZ1FA5WnVTlmRKCGhFLMq41uO7rkb6dpYXrSd3DKWM8pdApVhVERN9nyjCuvJ/exec',fails=0;
var $=function(i){return document.getElementById(i);};
function ev(n,p){try{gtag('event',n,p||{});}catch(e){}}
function pick(id,go,src){if(!I[id])return;$('cI').value=id;$('cN').textContent=I[id][0];$('cP').textContent=I[id][1];$('cHw').style.display=/^[vb]/.test(id)?'':'none';
 document.querySelectorAll('[data-pick]').forEach(function(b){var o=b.dataset.pick===id&&!b.closest('.rec');if(b.closest('li')){b.closest('li').classList.toggle('on',o);b.textContent=o?'선택됨':'고르기';}});
 if(go){$('apply').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});}if(src)ev('coach_pick',{item:id,src:src});}
function sit(k){var s=S[k];$('rec').innerHTML='<b>'+I[s[0]][0]+' · '+I[s[0]][1]+'</b><p>'+s[1]+'</p><button type="button" class="go" data-pick="'+s[0]+'">이걸로 신청하기</button>';
 document.querySelectorAll('#sit button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.s==k);});}
document.addEventListener('click',function(e){var b=e.target.closest('[data-pick]');if(b){pick(b.dataset.pick,true,b.closest('.rec')?'recommend':'list');return;}b=e.target.closest('#sit button');if(b){sit(b.dataset.s);ev('coach_situation',{s:b.textContent});}});
$('cI').onchange=function(){pick(this.value,false,'select');};
$('fm').onsubmit=function(e){e.preventDefault();var m=$('cM'),g=function(i){return $(i).value.trim();},em=g('cE'),id=g('cI'),b=$('cB');m.textContent='';
 if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)){m.textContent='이메일 주소를 확인해 주세요.';$('cE').focus();return;}
 if(!$('cA').checked){m.textContent='동의에 체크해 주세요.';return;}
 var now=new Date().toISOString(),q=new URLSearchParams(location.search).get('from')||'',d={timestamp:now,type:'deep_report_req',personalInfo:{email:em,jobPeriod:'[첨삭신청] '+I[id][0]+' '+I[id][1],consent:'Y'},totalScore:0,grade:'',sectionScores:[],sectionNames:[],answers:{},openAnswers:{41:'마감·면접일 '+g('cD')+' | 가능한 시간 '+g('cH')+' | 동의 '+now,42:'직무·회사 '+g('cT'),43:'고민 '+g('cW')},userAgent:navigator.userAgent,referrer:'coaching:'+q};
 b.disabled=true;b.textContent='보내는 중';var c=window.AbortController?new AbortController():null,t=setTimeout(function(){c&&c.abort();},15000);
 fetch(U,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(d),signal:c?c.signal:undefined}).then(function(r){return r.json();}).then(function(j){clearTimeout(t);if(!j||j.status!=='success')throw 0;ev('coach_submit',{item:id});
  var o=document.createElement('div');o.className='rec';o.innerHTML='<b>신청이 접수됐습니다</b><p style="margin:4px 0 0"></p>';o.querySelector('p').textContent=em+' 로 2일 안에 일정과 결제 방법을 보내 드립니다. 메일이 안 보이면 스팸함도 확인해 주세요.';$('fm').replaceWith(o);o.scrollIntoView({block:'center'});})
 .catch(function(){clearTimeout(t);fails++;ev('coach_fail',{n:fails});b.disabled=false;b.textContent='다시 보내기';if(fails<2)m.textContent='저장되지 않았습니다. 잠시 뒤 다시 보내 주세요.';else m.innerHTML='저장되지 않았습니다. <a href="https://open.kakao.com/o/sTpjuoQh" target="_blank" rel="noopener">카카오 문의</a>로 남겨 주시면 안내해 드립니다.';});};
var once=0;$('fm').addEventListener('focusin',function(){if(!once++)ev('coach_form_start');});
var h=new URLSearchParams(location.search).get('item');sit(0);pick(I[h]?h:'r2',false);if(I[h])pick(h,true);ev('coach_view',{from:new URLSearchParams(location.search).get('from')||''});
})();
</script>'''%(json.dumps({i:[n,won(p)] for i,_,n,_,_,p,_ in ITEMS},ensure_ascii=False),json.dumps([[i,t] for _,i,t in SIT],ensure_ascii=False))
    s=s[:c]+js+s[e:]
    s=re.sub(r'<script src="/assets/funnel[^>]*></script>\s*','',s)
    open('coaching.html','w').write(s);print('coaching.html',len(s))
main()
