import re,json,hashlib,os,shutil
R='/home/claude/work/re/';S='/home/claude/work/job3-site/'
s=open(S+'index.html',encoding='utf-8').read()
def put(src,name,ext):
    t=open(R+src,encoding='utf-8').read();h=hashlib.md5(t.encode()).hexdigest()[:8]
    for f in os.listdir(S+'assets'):
        if re.fullmatch(name+r'\.[0-9a-f]{8}\.'+ext,f): os.remove(S+'assets/'+f)
    open(S+f'assets/{name}.{h}.{ext}','w',encoding='utf-8').write(t);return f'/assets/{name}.{h}.{ext}'
CSS=put('home6.css','hv','css');JS=put('home6.js','hv','js')
AR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

ST=[('wait','calendar','결과를 기다려요'),('exam','watch','인적성이 코앞이에요'),('write','pen','서류를 쓰고 있어요'),('after','mic','면접을 보고 왔어요'),('leave','box','퇴사·이직 준비해요')]
def birth(k,to,btn,dark=0):
    return f'''<form class="bf" data-fn="{k}" action="{to}" novalidate><label for="bi-{k}">생년월일 8자리 (양력)</label><div class="fn__row"><input id="bi-{k}" type="text" inputmode="numeric" autocomplete="off" maxlength="10" placeholder="19990512"><button class="pill" type="submit">{btn}{AR}</button></div><p class="fn__err" role="alert"></p><p class="bf__n">재미로 보는 콘텐츠이며 결과를 예측하지 않습니다. 생일은 서버로 보내지 않습니다.</p></form>'''

def head(a,p): return f'<h2>{a}</h2><p class="st__p">{p}</p>'
P={
'wait':head('다음에 지원할 달을 정해 두세요','발표는 기다릴 수밖에 없습니다. 그동안 생일로 2027년 합격운이 강한 첫 달을 확인해 보세요.')+birth('home-wait','/tools/job-saju','내 달력 보기'),
'exam':head('한 문제로 지금 감을 확인해 보세요','10% 소금물 300g과 20% 소금물 200g을 섞으면 농도는 얼마일까요?')+f'<div data-fq="1"><div class="fn__opts op"><button type="button">12%</button><button type="button">14%</button><button type="button">15%</button><button type="button">16%</button></div><p class="fn__ex" data-ex="소금 70g, 전체 500g이므로 70 ÷ 500 = 14%입니다." aria-live="polite"></p><p class="tx2"><a class="tx" href="/aptitude" data-e="home_go">인적성 100문제 풀기{AR}</a><a class="tx" href="/gsat" data-e="home_go">GSAT 모의고사 60분{AR}</a></p></div>',
'write':head('먼저 고칠 곳부터 찾으세요','내 강점과 약점을 명확하게 설명할 수 있나요? 답하면 40문항 무료 진단으로 이어집니다.')+'<div data-fd="1"><div class="fn__opts op"><button type="button" data-v="5">매우 잘함</button><button type="button" data-v="4">잘함</button><button type="button" data-v="3">보통</button><button type="button" data-v="2">부족</button><button type="button" data-v="1">매우 부족</button></div></div>',
'after':head('잊기 전에 막힌 질문을 적어 두세요','분위기가 무슨 뜻이었는지 풀어 보고, 막힌 답 하나를 그 자리에서 고칩니다. 3분이면 네 영역 점수까지 무료로 나옵니다.')+f'<a class="pill" href="/tools/interview-review" data-e="home_go">오늘 면접 복기하기{AR}</a>',
'leave':head('옮길 시기를 먼저 정하세요','생일로 2027년 이직운이 붙는 달을 먼저 보고, 필요한 서류는 회사에 있을 때 챙기세요.')+birth('home-leave','/tools/new-year-job-luck-2027','이직운 보기')}
kv=f"""<section class="kv"><div class="wr"><h1>취업 준비, 지금 어디쯤인가요?</h1><p class="kv__s">고르면 지금 할 일 하나가 바로 열립니다.</p>
<div class="tb" role="tablist" aria-label="지금 내 상황"><s aria-hidden="true"></s>{''.join(f'<button class="dk" type="button" role="tab" id="b-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{t}</button>' for i,(k,o,t) in enumerate(ST))}</div>
<div class="pa gl"><div class="pa__t">{''.join(f'<div class="st{" on" if i==0 else ""}" id="p-{k}" role="tabpanel" aria-labelledby="b-{k}">{P[k]}</div>' for i,(k,*_) in enumerate(ST))}</div><div class="pa__o" aria-hidden="true">{''.join(f'<img src="/assets/home/kv-{o}.webp" width="300" height="300" alt=""{" class=on fetchpriority=high" if i==0 else " loading=lazy"}>' for i,(k,o,t) in enumerate(ST))}</div></div></div></section>"""
# 결과 예시 4종
import math
ax=json.load(open(R+'areas.json'));val=[.82,.42,.66,.5,.74]
def pt(i,r): a=-math.pi/2+i*2*math.pi/5; return f'{110+96*r*math.cos(a):.1f},{104+96*r*math.sin(a):.1f}'
TA=['속도와 정확도를 봅니다. 선지를 먼저 읽고 지문을 훑으세요.','선지 사이 차이를 먼저 보면 어림셈으로 풀리는 문제가 많습니다.','명제는 대우만 참입니다. 조건 배열은 반드시 표로 그리세요.','전부 계산하지 말고 묻는 항목만 골라 읽으세요.']
TD=['경험 8~10개를 표로 정리하는 것부터 시작하세요.','인재상보다 채용 공고와 최근 6개월 뉴스를 읽으세요.','경험을 상황·행동·결과로 나눠 다시 써 보세요.','아는 답보다 소리 내어 말해 본 답이 남습니다.','의지보다 매일 같은 시간에 하는 루틴이 오래갑니다.']
pick=lambda cls,items,on,tips:''.join(f'<button type="button" class="{cls}{" on" if k==on else ""}" aria-pressed="{"true" if k==on else "false"}" data-t="{tips[k]}">{x}</button>' for k,x in enumerate(items))
f1='<figure class="fg f-cal"><div class="ex6"><span>예시 생일</span>'+''.join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}" data-m="{m}">{b}</button>' for k,(b,m) in enumerate([('1999.5.12','1,11,12'),('1997.11.3','2,4,5'),('2002.3.15','7,8,9')]))+'</div><div class="cl">'+''.join(f'<span class="{"s" if m in(1,11,12) else ""}" style="--i:{m}">{m}월</span>' for m in range(1,13))+'</div><figcaption>파란 달이 합격운이 강한 달이고, 처음 오는 한 달은 무료로 봅니다. 재미로 보는 콘텐츠이며 합격을 예측하지 않습니다.</figcaption></figure>'
f2='<figure class="fg f-bar"><div class="br">'+pick('bt',[f'<span>{n}</span><i><u style="--w:{v*4}%"></u></i><b>{v}/25</b>' for n,v in [('언어논리',21),('수리논리',13),('추리',18),('자료해석',10)]],3,TA)+f'</div><figcaption class="tip" aria-live="polite">{TA[3]}</figcaption></figure>'
rad='<svg class="rad" viewBox="0 0 220 200" aria-hidden="true">'+''.join(f'<polygon points="{" ".join(pt(i,x) for i in range(5))}" fill="none" stroke="#c3cce0"/>' for x in (.5,1))+f'<polygon class="p" points="{" ".join(pt(i,v) for i,v in enumerate(val))}"/>'+''.join(f'<circle class="{"on" if i==1 else ""}" cx="{pt(i,v).split(",")[0]}" cy="{pt(i,v).split(",")[1]}" r="6"/>' for i,v in enumerate(val))+'</svg>'
f3='<figure class="fg f-rad"><div class="rr">'+rad+'<div>'+pick('rt',[f'<span>{a}</span><b>{round(v*100)}</b>' for a,v in zip(ax,val)],1,TD)+f'</div></div><figcaption class="tip" aria-live="polite">{TD[1]}</figcaption></figure>'
f4='<figure class="fg f-ch"><p class="cq">우리 회사에 왜 지원했나요?</p><p class="ca" data-a="성장 가능성이 높아서 지원했습니다." data-b="매장에서 재고가 맞지 않는 이유를 끝까지 찾아본 적이 있습니다. 그 일을 업으로 하고 싶어 물류 직무에 지원했습니다.">성장 가능성이 높아서 지원했습니다.</p><button type="button" class="cb" aria-pressed="false">이 답 고쳐 보기</button><figcaption>막힌 답 하나까지 무료로 고칩니다.</figcaption></figure>'
CD=[('2027 합격 달력','지원을 몰아서 낼 달과 준비할 달을 나눠 줍니다.',f1,'일주와 성향, 합격운이 강한 첫 달','13개월 전체와 달마다 할 일','/tools/job-saju','내 생일로 확인하기|생년월일만 입력'),
('인적성 100문제','풀면 바로 채점되고 어디서 점수가 새는지 보입니다.',f2,'100문제와 해설, 영역별 점수','약점 맞춤 4주 계획, 추가 40문제','/aptitude','10문제 풀어 보기|가입 없이 바로 채점'),
('취업 준비도 진단','40문항에 답하면 다섯 영역 가운데 빈 곳이 드러납니다.',f3,'총점과 약한 영역, 먼저 할 일','문항별 처방과 4주 계획','/diagnosis','내 약점 찾기|40문항, 5~10분'),
('면접 복기','분위기를 풀이하고, 막힌 답을 쓸 수 있는 문장으로 바꿉니다.',f4,'시그널 해석, 점수, 답 하나 고치기','나머지 막힌 질문의 예시 답과 꼬리 질문','/tools/interview-review','내 답 고쳐 보기|3분이면 끝')]
sm='<section class="sc"><h2>해 보면 이런 결과가 나옵니다</h2><p class="sub">예시를 눌러 보세요. 시작은 모두 무료이고 가입도 필요 없습니다. 더 자세한 내용만 유료 리포트로 나눴습니다.</p><div class="cd">'+''.join(f'<article>{v}<h3>{t}</h3><p>{d}</p><div class="go"><a class="pill" href="{u}" data-e="home_go">{b.split("|")[0]}{AR}</a><span>{b.split("|")[1]}</span></div><dl><dt>무료</dt><dd>{f}</dd><dt>유료 리포트</dt><dd>{x}</dd></dl></article>' for t,d,v,f,x,u,b in CD)+'</div></section>'
# 공채
def gr(rows,span,months,first):
    o=''
    for i,(slug,n,a,b,t) in enumerate(rows):
        l=a/span*100;w=((b if b else a+3)-a)/span*100
        r=l+w; lab=f'left:{r+1.4:.1f}%' if r<78 else f'right:{100-l+1.4:.1f}%'
        o+=f'<a href="/company/{slug}">{n}<span class="gr__b"><i style="left:{l:.1f}%;width:{w:.1f}%;--i:{i}{";opacity:.55" if not b else ""}"></i><em style="{lab}">{t}</em></span></a>'
    m=''.join(f'<span style="left:{x/span*100:.1f}%">{y}</span>' for x,y in months)
    return f'<div class="gr{" on" if first else ""}"><div class="gr__m">{m}</div>{o}</div>'
# 상반기 기준 3/1=0 (3월 31일)
h1=gr([('lotte','롯데',3,None,'3월 4일부터'),('samsung','삼성',9,17,'3월 10~17일'),('sk-hynix','SK하이닉스',9,23,'3월 10~23일'),('cj','CJ',17,32,'3월 18일~4월 1일'),('kia','기아',31,44,'4월 1~13일')],45,[(0,'3월'),(31,'4월')],1)
# 하반기 기준 8/17=0 : 8/20=3, 8/24=7, 9/1=15, 9/30=45
h2=gr([('sk-hynix','SK하이닉스',3,10,'8월 20~26일'),('lg','LG전자',7,28,'8월 24일~9월 13일'),('hyundai','현대자동차',15,29,'9월 1~14일'),('posco','포스코',15,31,'9월 1~16일'),('lotte','롯데',15,None,'9월 1일부터'),('samsung','삼성',22,30,'9월 8~15일'),('kia','기아',29,44,'9월 15~29일'),('cj','CJ',30,45,'9월 16~30일')],46,[(0,'8월'),(15,'9월')],0)

gc=f"""<section class="gc"><div class="sc"><div class="gc__g"><div class="gc__l"><h2>다음 공채까지</h2><p class="gc__d" id="dday">3월 4일</p><p class="sub">2026년에는 롯데가 3월 4일에 가장 먼저 열었습니다. 2027년에도 같은 날 열린다고 보고 센 날짜입니다. 실제 일정은 회사 발표로 확인하세요.</p><a class="tx" href="/blog/hiring-schedule-2027-first-half">2027 상반기 공채 일정{AR}</a></div><div class="gc__r"><div class="seg"><s aria-hidden="true"></s><button type="button" aria-pressed="true">2026 상반기</button><button type="button" aria-pressed="false">2026 하반기</button></div>{h1}{h2}</div></div>
<div class="gc__s"><h3>남은 기간, 이 순서로 준비하세요</h3><ol><li><a href="/cover-letter"><b>1월</b><span>자소서 공통 문항 초안을 써 둡니다</span></a></li><li><a href="/gsat"><b>2월</b><span>인적성 유형을 익히고 시간을 재며 풉니다</span></a></li><li><a href="/company-analysis"><b>3월</b><span>공고를 보고 회사별로 고쳐 냅니다</span></a></li></ol></div></div></section>"""
T=[('자소서·이력서',[('resume-builder','이력서 만들기'),('career-description','경력기술서'),('star','STAR 경험 정리'),('word-count','글자수 세기')]),('면접',[('interview-question-picker','면접 질문 뽑기'),('timer','1분 자기소개 타이머'),('dday','디데이')]),('급여·퇴사',[('salary','연봉 실수령액'),('unemployment-benefit','실업급여'),('severance','퇴직금'),('resignation-letter','사직서 양식'),('employment-certificate','재직·경력증명서')])]
tl='<section class="tl"><div class="sc"><h2>자소서 초안, 지금 시작하세요</h2><p class="sub">쓰는 대로 글자수를 셉니다. 쓴 내용은 이 화면 밖으로 나가지 않습니다.</p><div class="tl__g"><div class="wc gl"><div class="wc__h"><label for="wct">제한 글자수</label><div class="lm">'+''.join(f'<button type="button" data-l="{n}" aria-pressed="{"true" if n==500 else "false"}">{n:,}자</button>' for n in (500,700,1000))+'</div></div><textarea id="wct">저는 고객이 두 번 묻지 않게 하는 사람입니다. 카페에서 일하며 자주 들어온 질문을 모아 안내판을 새로 만들었습니다.</textarea><div class="wc__b"><i></i></div><div class="wc__r"><b id="wca">0자</b><span id="wcs"></span></div></div><div class="tg">'+''.join(f'<div><h3>{h}</h3>'+''.join(f'<a href="/tools/{u}">{n}</a>' for u,n in l)+'</div>' for h,l in T)+f'<a class="tx" href="/tools">도구 전체 보기{AR}</a></div></div></div></section>'
n_blog=len([f for f in os.listdir(S+'blog') if f.endswith('.html') and f!='index.html']);n_tool=len([f for f in os.listdir(S+'tools') if f.endswith('.html')])
faq=json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>',s).group(1))['mainEntity']
ab=f'<section class="sc ab"><div><h2>15년차 인사담당자가 씁니다</h2><p>서류를 고르고 면접을 진행하는 쪽에서 무엇을 보는지 풀어 씁니다. 지금까지 글 {n_blog}편과 도구 {n_tool}개를 만들었습니다.</p><p>확정된 제도와 추진 중인 내용을 나눠 적고, 확인하지 못한 커트라인은 비공식이라고 밝힙니다. 특정 회사의 내부 정보는 쓰지 않습니다.</p><a class="tx" href="/editorial-policy">글을 만드는 기준{AR}</a></div><div><h2>자주 묻는 질문</h2>'+''.join(f'<div class="q"><h3><button type="button" aria-expanded="false">{x["name"]}</button></h3><div class="q__a"><div><p>{x["acceptedAnswer"]["text"]}</p></div></div></div>' for x in faq)+'</div></section>'
en=f'<section class="en"><div class="sc"><div><h2>아직 무엇부터 할지 모르겠다면</h2><p class="sub">40문항에 답하면 가장 약한 영역이 나옵니다. 5~10분 걸립니다.</p></div><a class="pill" href="/diagnosis" data-e="home_go">무료로 진단하기{AR}</a></div></section>'
main='<main class="hv">'+'\n'.join([kv,sm,gc,tl,ab,en])+'\n</main>'
i=s.find('<main');j=s.find('</main>')+7;k=s.find('<footer class="footer">')
s=s[:i]+main+'\n'+s[k:]
s=re.sub(r'\s*<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>','',s)
s=re.sub(r'<link[^>]+(IBM\+Plex|pretendardvariable)[^>]*>\s*','',s)
F='<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />\n  '
s=re.sub(r'<link rel="stylesheet" href="/assets/(home|hv)\.[0-9a-f]+\.css" />',f'<link rel="preload" as="image" href="/assets/home/kv-calendar.webp" fetchpriority="high" />\n  {F}<link rel="stylesheet" href="{CSS}" />',re.sub(r'<link rel="preload" as="image"[^>]*>\s*','',s),1)
s=re.sub(r'<body[^>]*>','<body class="home">',s,1)
s=re.sub(r'<script src="/assets/hv\.[^>]*></script>\s*','',s)
i=s.rfind('</body>');s=s[:i]+f'<script src="{JS}" defer></script>\n'+s[i:]
for u in set(re.findall(r'href="(/[^"#?]*)',main)):
    if u.startswith('/assets') or u=='/':continue
    if not(os.path.exists(S+u[1:]+'.html') or os.path.exists(S+u[1:]+'/index.html')): print('MISSING',u)
open(S+'index.html','w',encoding='utf-8').write(s);print(len(s),n_blog,n_tool,CSS,JS)
