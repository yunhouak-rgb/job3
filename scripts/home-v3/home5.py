import re,json,hashlib,os,shutil
R='/home/claude/work/re/';S='/home/claude/work/job3-site/'
s=open(S+'index.html',encoding='utf-8').read()
def put(src,name,ext):
    t=open(R+src,encoding='utf-8').read();h=hashlib.md5(t.encode()).hexdigest()[:8]
    for f in os.listdir(S+'assets'):
        if re.fullmatch(name+r'\.[0-9a-f]{8}\.'+ext,f): os.remove(S+'assets/'+f)
    open(S+f'assets/{name}.{h}.{ext}','w',encoding='utf-8').write(t);return f'/assets/{name}.{h}.{ext}'
CSS=put('home5.css','hv','css');JS=put('home5.js','hv','js')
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
kv=f"""<section class="kv"><div class="wr"><h1>취업 준비, 지금 어디쯤인가요?</h1><p class="kv__s">상황을 고르면 지금 할 일 하나를 바로 시작할 수 있습니다.</p>
<div class="tb" role="tablist" aria-label="지금 내 상황"><s aria-hidden="true"></s>{''.join(f'<button class="dk" type="button" role="tab" id="b-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}>{t}</button>' for i,(k,o,t) in enumerate(ST))}</div>
<div class="pa gl"><div class="pa__t">{''.join(f'<div class="st{" on" if i==0 else ""}" id="p-{k}" role="tabpanel" aria-labelledby="b-{k}">{P[k]}</div>' for i,(k,*_) in enumerate(ST))}</div><div class="pa__o" aria-hidden="true">{''.join(f'<img src="/assets/home/kv-{o}.webp" width="300" height="300" alt=""{" class=on fetchpriority=high" if i==0 else " loading=lazy"}>' for i,(k,o,t) in enumerate(ST))}</div></div></div></section>"""
# 결과 예시 4종
import math
ax=json.load(open(R+'areas.json'));val=[.82,.42,.66,.5,.74]
def pt(i,r): a=-math.pi/2+i*2*math.pi/5; return f'{160+88*r*math.cos(a):.1f},{100+88*r*math.sin(a):.1f}'
def tx(i,a):
    x,y=map(float,pt(i,1.14).split(','));return f'<text x="{x:.0f}" y="{y+(-1 if i==0 else 11 if i in(2,3) else 4):.0f}" text-anchor="{["middle","start","start","end","end"][i]}">{a}</text>'
rad='<svg class="rad" viewBox="0 -14 320 212" role="img" aria-label="예시 결과. 기업·직무 영역이 가장 낮습니다">'+''.join(f'<polygon points="{" ".join(pt(i,r) for i in range(5))}" fill="none" stroke="#c3cce0"/>' for r in (.5,1))+f'<polygon class="p" points="{" ".join(pt(i,v) for i,v in enumerate(val))}"/>'+''.join(tx(i,a) for i,a in enumerate(ax))+'</svg>'
bars='<div class="br">'+''.join(f'<p{" class=w" if n=="자료해석" else ""}><span>{n}</span><i><u style="width:{v*4}%"></u></i><b>{v}/25</b></p>' for n,v in [('언어논리',21),('수리논리',13),('추리',18),('자료해석',10)])+'</div>'
cal='<div class="cl" role="img" aria-label="1999년 5월 12일생 예시. 합격운이 강한 달은 1월, 11월, 12월">'+''.join(f'<span{" class=s" if m in(1,11,12) else ""}>{m}월</span>' for m in range(1,13))+'</div>'
chat='<div class="ch"><p><b>전</b><s>성장 가능성이 높아서 지원했습니다.</s></p><p><b>후</b><span>매장에서 재고가 맞지 않는 이유를 끝까지 찾아본 적이 있습니다. 그 일을 업으로 하고 싶어 물류 직무에 지원했습니다.</span></p></div>'
CD=[('2027 합격 달력','지원을 몰아서 낼 달과 준비할 달을 나눠 줍니다.',cal,'1999년 5월 12일생 예시. 재미로 보는 콘텐츠이며 합격을 예측하지 않습니다.','일주와 성향, 합격운이 강한 첫 달','13개월 전체와 달마다 할 일','/tools/job-saju','내 달력 만들기'),
('인적성 100문제','풀면 바로 채점되고 어느 영역에서 점수가 새는지 보입니다.',bars,'예시 점수','100문제와 해설, 영역별 점수','약점 맞춤 4주 계획, 추가 40문제','/aptitude','문제 풀기'),
('취업 준비도 진단','40문항에 답하면 다섯 영역 가운데 빈 곳이 드러납니다.',rad,'예시 결과','총점과 약한 영역','문항별 처방','/diagnosis','진단 시작하기'),
('면접 복기','분위기를 풀이하고, 막힌 답을 다음 면접에서 쓸 문장으로 바꿉니다.',chat,'예시 답변','시그널 해석, 점수, 답 하나 고치기','나머지 막힌 질문의 예시 답과 꼬리 질문','/tools/interview-review','복기 시작하기')]
sm='<section class="sc"><h2>결과는 이렇게 나옵니다</h2><p class="sub">네 가지 모두 가입 없이 무료로 시작합니다. 더 자세한 내용이 필요할 때만 리포트를 고르면 됩니다.</p><div class="cd">'+''.join(f'<article><h3>{t}</h3><p>{d}</p><figure>{v}<figcaption>{c}</figcaption></figure><dl><dt>무료</dt><dd>{f}</dd>'+(f'<dt>리포트</dt><dd>{r}</dd>' if r else '')+f'</dl><a class="tx" href="{u}" data-e="home_go">{b}{AR}</a></article>' for t,d,v,c,f,r,u,b in CD)+'</div></section>'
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

gc=f"""<section class="sc gc"><div class="gc__t"><div><h2>다음 공채까지 <span id="dday">3월 4일</span></h2><p class="sub">2026년에 가장 먼저 연 롯데의 접수 시작일(3월 4일)을 2027년에 대입했습니다. 2027년 일정은 회사 발표가 기준입니다.</p></div><div class="seg"><button type="button" aria-pressed="true">2026 상반기</button><button type="button" aria-pressed="false">2026 하반기</button></div></div>{h1}{h2}<p class="tx2"><a class="tx" href="/blog/hiring-schedule-2027-first-half">2027 상반기 공채 일정{AR}</a><a class="tx" href="/schedule-2026-h2">2026 하반기 일정표{AR}</a></p></section>"""
T=[('자소서·이력서',[('resume-builder','이력서 만들기'),('career-description','경력기술서'),('star','STAR 경험 정리'),('word-count','글자수 세기')]),('면접',[('interview-question-picker','면접 질문 뽑기'),('timer','1분 자기소개 타이머'),('dday','디데이')]),('급여·퇴사',[('salary','연봉 실수령액'),('unemployment-benefit','실업급여'),('severance','퇴직금'),('resignation-letter','사직서 양식'),('employment-certificate','재직·경력증명서')])]
tl='<section class="tl"><div class="sc"><h2>서류는 여기서 바로 준비합니다</h2><p class="sub">자소서를 붙여 넣으면 글자수를 셉니다. 쓴 내용은 이 화면 밖으로 나가지 않습니다.</p><div class="tl__g"><div class="wc gl"><label for="wct">500자 항목 기준</label><textarea id="wct">저는 고객이 두 번 묻지 않게 하는 사람입니다. 카페에서 일하며 자주 들어온 질문을 모아 안내판을 새로 만들었습니다.</textarea><div class="wc__b"><i></i></div><div class="wc__r"><b id="wca">0자</b><span id="wcs"></span></div></div><div class="tg">'+''.join(f'<div><h3>{h}</h3>'+''.join(f'<a href="/tools/{u}">{n}</a>' for u,n in l)+'</div>' for h,l in T)+f'<a class="tx" href="/tools">도구 전체 보기{AR}</a></div></div></div></section>'
n_blog=len([f for f in os.listdir(S+'blog') if f.endswith('.html') and f!='index.html']);n_tool=len([f for f in os.listdir(S+'tools') if f.endswith('.html')])
faq=json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>',s).group(1))['mainEntity']
ab=f'<section class="sc ab"><div><h2>누가 만드나요</h2><p>15년차 인사담당자가 서류를 고르고 면접을 진행하는 쪽에서 무엇을 보는지 풀어 씁니다. 지금까지 글 {n_blog}편과 도구 {n_tool}개를 만들었습니다.</p><p>확정된 제도와 추진 중인 내용을 나눠 적고, 확인하지 못한 커트라인은 비공식이라고 밝힙니다. 특정 회사의 내부 정보는 쓰지 않습니다.</p><a class="tx" href="/editorial-policy">글을 만드는 기준{AR}</a></div><div><h2>자주 묻는 질문</h2>'+''.join(f'<div class="q"><h3><button type="button" aria-expanded="false">{x["name"]}</button></h3><div class="q__a"><div><p>{x["acceptedAnswer"]["text"]}</p></div></div></div>' for x in faq)+'</div></section>'
en=f'<section class="en"><div class="sc"><div><h2>무엇부터 할지 모르겠다면</h2><p class="sub">40문항 진단으로 가장 약한 영역부터 정하세요. 5~10분 걸립니다.</p></div><a class="pill" href="/diagnosis" data-e="home_go">무료로 진단하기{AR}</a></div></section>'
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
