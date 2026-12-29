import re,json,hashlib,os,shutil
R='/home/claude/work/re/';S='/home/claude/work/job3-site/'
s=open(S+'index.html',encoding='utf-8').read()
def put(src,name,ext):
    t=open(R+src,encoding='utf-8').read();h=hashlib.md5(t.encode()).hexdigest()[:8]
    for f in os.listdir(S+'assets'):
        if re.fullmatch(name+r'\.[0-9a-f]{8}\.'+ext,f): os.remove(S+'assets/'+f)
    open(S+f'assets/{name}.{h}.{ext}','w',encoding='utf-8').write(t);return f'/assets/{name}.{h}.{ext}'
CSS=put('home3.css','hv','css');JS=put('home.js','hv','js')
AR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
ST=[('wait','calendar','결과를 기다려요','다음 지원할 달','#1f3bff',0),('exam','watch','인적성이 코앞이에요','한 문제부터','#ff6a3d',1),('write','pen','서류를 쓰고 있어요','먼저 고칠 곳','#ffc933',1),('after','mic','면접을 보고 왔어요','3분 복기','#0b7a5e',0),('leave','box','퇴사·이직 준비해요','옮길 시기','#bfddff',1)]
def birth(k,to,btn,dark):
    return f'''<form class="bf" data-fn="{k}" action="{to}" novalidate><label for="bi-{k}">생년월일 8자리 (양력)</label><div class="fn__row"><input id="bi-{k}" type="text" inputmode="numeric" autocomplete="off" maxlength="10" placeholder="19990512"><button class="pill{' pill--y' if dark else ''}" type="submit">{btn}{AR}</button></div><p class="fn__err" role="alert"></p><p class="bf__n">재미로 보는 콘텐츠이며 결과를 예측하지 않습니다. 생일은 서버로 보내지 않습니다.</p></form>'''
def head(a,b): return f'<h2><span><b>{a}</b></span><span><b>{b}</b></span></h2>'
P={
'wait':head('결과는 못 바꿔도','다음 달은 고른다')+'<div class="st__b"><p>생일을 넣으면 2027년에 합격운이 강한 첫 달이 바로 나옵니다. 지원을 몰아서 할 때를 정해 두세요.</p>'+birth('home-wait','/tools/job-saju','내 달력 보기',0)+'</div>',
'exam':head('10초 안에','풀 수 있나요?')+f'<div class="st__b" data-fq="1"><p>10% 소금물 300g과 20% 소금물 200g을 섞으면 농도는?</p><div class="fn__opts op"><button type="button">12%</button><button type="button">14%</button><button type="button">15%</button><button type="button">16%</button></div><p class="fn__ex" data-ex="소금 70g, 전체 500g이므로 70 ÷ 500 = 14%입니다." aria-live="polite">누르면 바로 채점하고 풀이를 보여 줍니다.</p><a class="pill" href="/aptitude" data-e="home_go">100문제 무료로 풀기{AR}</a></div>',
'write':head('열 번 고쳤는데','왜 그대로일까')+'<div class="st__b" data-fd="1"><p>고칠 곳을 모르면 같은 자리를 맴돕니다. 첫 질문부터 답해 보세요.<br><b>내 강점과 약점을 명확하게 설명할 수 있나요?</b></p><div class="fn__opts op"><button type="button" data-v="5">매우 잘함</button><button type="button" data-v="4">잘함</button><button type="button" data-v="3">보통</button><button type="button" data-v="2">부족</button><button type="button" data-v="1">매우 부족</button></div><p>고르면 40문항 무료 진단으로 이어집니다.</p></div>',
'after':head('잊기 전에','막힌 질문부터')+f'<div class="st__b"><p>분위기가 무슨 뜻이었는지 풀어 보고, 막힌 답 하나를 그 자리에서 고칩니다. 3분이면 끝나고 네 영역 점수까지 무료입니다.</p><a class="pill pill--y" href="/tools/interview-review" data-e="home_go">오늘 면접 복기하기{AR}</a></div>',
'leave':head('나가는 건','옮길 달을 정하고')+'<div class="st__b"><p>2027년에 이직운이 어느 달에 붙는지 먼저 보고, 서류는 회사에 있을 때 챙기세요.</p>'+birth('home-leave','/tools/new-year-job-luck-2027','이직운 보기',0)+'</div>'}
dial=''.join(f'<line x1="500" y1="{8 if i%5 else 0}" x2="500" y2="{30 if i%5 else 62}" transform="rotate({i*3} 500 500)" stroke-width="{2.5 if i%5 else 5}"/>' for i in range(120))
kv=f'''<section class="kv"><div class="kv__wipe"></div><div class="kv__dial" aria-hidden="true"><svg viewBox="0 0 1000 1000" fill="none" stroke="currentColor"><circle cx="500" cy="500" r="395" stroke-width="2" stroke-dasharray="2 14" stroke-linecap="round"/>{dial}</svg></div>
<h1>취업 준비, 지금 어디쯤인가요?</h1>
<div class="kv__in"><div class="kv__txt">{''.join(f'<div class="st{" on" if i==0 else ""}" id="p-{k}" role="tabpanel" aria-labelledby="b-{k}">{P[k]}</div>' for i,(k,*_) in enumerate(ST))}</div>
<div class="kv__obj" aria-hidden="true"><div class="kv__fl">{''.join(f'<img src="/assets/home/kv-{o}.webp" width="880" height="880" alt=""{" class=on fetchpriority=high" if i==0 else " loading=lazy"}>' for i,(k,o,*_) in enumerate(ST))}</div></div></div>
<div class="dock"><div class="dock__r" role="tablist" aria-label="지금 내 상황">{''.join(f'<button class="dk" type="button" role="tab" id="b-{k}" aria-controls="p-{k}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"} data-bg="{c}" data-lt="{l}"><img src="/assets/home/kv-{o}-s.webp" width="64" height="64" alt=""><div><b>{t}</b><span>{d}</span></div><i></i></button>' for i,(k,o,t,d,c,l) in enumerate(ST))}</div></div></section>'''
# 시연
import math
ax=['자기 이해','기업·직무','자소서','면접','멘탈'];ax=json.load(open(R+'areas.json'))
val=[.82,.42,.66,.5,.74]
def pt(i,r): a=-math.pi/2+i*2*math.pi/5; return f'{200+150*r*math.cos(a):.1f},{200+150*r*math.sin(a):.1f}'
rad='<svg class="rad" viewBox="-10 10 450 370" aria-hidden="true">'+''.join(f'<polygon points="{" ".join(pt(i,r) for i in range(5))}" fill="none" stroke="#0c1230" stroke-opacity=".3" stroke-width="2"/>' for r in (.33,.66,1))+f'<polygon class="p" points="{" ".join(pt(i,v) for i,v in enumerate(val))}"/>'+''.join(f'<text x="{pt(i,1.12).split(",")[0]}" y="{float(pt(i,1.12).split(",")[1])+(-4 if i==0 else 18 if i in(2,3) else 6):.1f}" text-anchor="{["middle","start","middle","middle","end"][i]}">{a}</text>' for i,a in enumerate(ax))+'</svg>'
def omr(n,v,d): return f'<div><b>{n}<span>{v} / 25</span></b><p>'+''.join(f'<i{" class=f" if j<v else ""} style="--i:{j+d}"></i>' for j in range(25))+'</p></div>'
SC=[
('#1f3bff','2027 합격 달력','생일로 계산한 달별 흐름입니다. 지원을 몰아서 낼 달과 준비할 달을 나눠 줍니다.',[('무료','일주와 성향, 올해 흐름, 합격운이 강한 첫 달'),('리포트','13개월 전체와 달마다 할 일')],'/tools/job-saju','내 달력 만들기',
 '<p class="sn__t">1999년 5월 12일생이<br>지원을 몰아야 할 달</p><div class="cal">'+''.join(f'<span class="{"s" if m in(1,11,12) else ""}" style="--i:{m}">{m}</span>' for m in range(1,13))+'</div><p class="sn__c">예시 화면입니다. 재미로 보는 콘텐츠이며 합격을 예측하지 않습니다.</p>'),
('#ff6a3d','인적성 100문제','언어·수리·추리·자료해석 25문항씩. 답을 고르면 바로 채점하고 풀이가 나옵니다.',[('무료','100문제와 해설, 영역별 점수'),('리포트','약한 유형 진단과 4주 계획')],'/aptitude','문제 풀러 가기',
 '<p class="sn__t" style="color:#0c1230">어디서 점수가 새는지<br>영역별로 보입니다</p><div class="omr">'+omr('언어논리',21,0)+omr('수리논리',13,6)+omr('추리',18,12)+omr('자료해석',10,18)+'</div><p class="sn__c" style="color:#0c1230">예시 점수입니다.</p>'),
('#ffc933','취업 준비도 진단','40문항에 답하면 다섯 영역의 빈틈이 드러납니다. 총점보다 영역 사이 차이를 보세요.',[('무료','총점과 약한 영역'),('리포트','문항별 처방')],'/diagnosis','진단 시작하기',
 '<p class="sn__t" style="color:#0c1230">움푹 들어간 쪽부터<br>고치면 됩니다</p>'+rad+'<p class="sn__c" style="color:#0c1230">예시 결과입니다.</p>'),
('#0b7a5e','면접 복기 테스트','면접 분위기를 하나씩 풀이하고, 막힌 답을 다음 면접에서 쓸 문장으로 바꿉니다.',[('무료','시그널 12가지 해석, 네 영역 점수, 답 하나 고치기'),('입력 내용','서버로 보내지 않습니다')],'/tools/interview-review','복기 시작하기',
 '<p class="sn__t">막힌 답 하나를<br>이렇게 고칩니다</p><div class="chat"><p>우리 회사에 왜 지원했나요?</p><p><span>성장 가능성이 높아서</span> 지원했습니다.</p><p>매장 아르바이트를 하며 재고가 맞지 않는 이유를 끝까지 찾아본 적이 있습니다. 그 일을 업으로 하고 싶어 물류 직무에 지원했습니다.</p></div>')]
dm='<section class="sc dm" style="padding-bottom:0"><div class="dm__l">'+''.join(f'<article class="dm__s{" on" if i==0 else ""}" data-bg="{c}"><div class="dm__m"></div><h{3 if 1 else 2}>{t}</h3><p>{d}</p><dl>'+''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in dl)+f'</dl><p><a class="pill" href="{u}" data-e="home_go">{b}{AR}</a></p></article>' for i,(c,t,d,dl,u,b,_) in enumerate(SC))+'</div><div class="dm__v">'+''.join(f'<div class="sn{" on" if i==0 else ""}">{x[-1]}</div>' for i,x in enumerate(SC))+'</div></section>'
dmh='<section class="sc" style="padding-bottom:40px"><h2 class="sc__h">풀어 보고, 넣어 보고, 바로 압니다</h2><p class="sc__p">가입 없이 기본 결과까지 무료입니다. 더 자세히 보고 싶을 때만 리포트를 고르면 됩니다.</p></section>'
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
gc=f'''<section class="gc"><div class="sc"><div class="gc__t"><div><h2 class="sc__h">2026년 공채는<br>이때 열렸습니다</h2><div class="seg"><button type="button" aria-pressed="true">2026 상반기</button><button type="button" aria-pressed="false">2026 하반기</button></div></div><p class="gc__d"><b id="dday">3월 4일</b>2026년 롯데 접수 시작일(3월 4일)을 2027년에 대입하면 남은 날</p></div>{h1}{h2}<p class="gc__n">신입 공채 서류 접수 기준이며 롯데는 시작일만 표시했습니다. 2027년 일정은 회사 발표가 기준입니다. <a href="/blog/hiring-schedule-2027-first-half">2027 상반기 공채 일정</a>, <a href="/schedule-2026-h2">2026 하반기 일정표</a></p></div></section>'''
# 짧은 답
QA=[('서류','서류 결과는 언제 나오나요?','보통 마감 후 1~2주 안에 나옵니다. 공고에 발표일이 적혀 있으면 그날이 기준입니다. 수시채용에서 2주 넘게 소식이 없으면 다음 지원을 이어 가는 편이 현실적입니다.','/blog/document-result-notification','발표 시기와 연락 시간 자세히'),
('면접','최종면접까지 가면 얼마나 붙나요?','기업은 합격률을 공개하지 않습니다. 보통 채용 인원의 2~3배수를 부르기 때문에 산술적으로 30~50% 수준으로 봅니다. 회사와 직무에 따라 차이가 큽니다.','/blog/final-interview-pass-rate','최종면접에서 떨어지는 이유'),
('면접','면접 분위기가 좋았으면 합격인가요?','분위기와 합격은 관계가 약합니다. 편하게 진행하는 것은 평소 모습을 보려는 방식일 때가 많고, 압박 질문이 많았다고 탈락도 아닙니다.','/blog/interview-atmosphere-signal','합격 시그널과 순서의 의미'),
('면접','면접장에는 몇 분 전에 가야 하나요?','건물 근처에는 20~30분 전, 접수처에는 10분 전이 좋습니다. 30분 넘게 일찍 들어가면 담당자에게 부담이 됩니다.','/blog/interview-arrival-time','면접 당일 도착 시간'),
('서류','자소서는 글자수를 얼마나 채우나요?','제한의 80~95%가 안전합니다. 500자 항목이면 400~475자, 1,000자 항목이면 800~950자입니다.','/blog/cover-letter-length','공백 포함 여부와 초과했을 때'),
('서류','희망연봉 칸에는 뭐라고 쓰나요?','신입은 "회사 내규에 따름"이 무난합니다. 초임이 정해져 있는 곳이 많아 숫자를 쓸 이득이 적습니다. 경력은 현재 연봉을 기준으로 범위를 적으세요.','/blog/desired-salary-writing','신입·경력 기재 예시'),
('시험','인적성은 어느 영역부터 해야 하나요?','연습 효과가 가장 큰 영역은 추리입니다. 틀린 문제는 유형끼리 묶어 다시 풀어야 약한 곳이 보입니다.','/blog/aptitude-test-question-types','유형별 예시 문제'),
('시험','2027년 한국사 시험은 언제인가요?','2월 13일, 5월 23일, 8월 7일, 10월 16일, 11월 27일 다섯 번입니다. 첫 시험 접수는 1월 12~19일입니다.','/blog/korean-history-exam-2027','회차별 접수일과 발표일'),
('퇴사','이직확인서를 회사가 안 내주면요?','요청받은 날부터 10일 안에 회사가 제출해야 합니다. 끝내 내지 않으면 고용센터가 회사에 요구하고, 대체 자료로 실업급여를 먼저 신청할 수 있습니다.','/blog/separation-certificate-guide','고용24에서 처리 조회하는 법'),
('퇴사','퇴직증명서는 인터넷으로 떼나요?','일반 회사는 인터넷 발급이 안 되고 전 직장 인사팀에 요청합니다. 퇴직 후 3년 이내면 청구할 수 있고 회사는 거부할 수 없습니다.','/blog/employment-certificate-guide','대체 서류와 양식'),
('퇴사','사직서 사유는 어떻게 쓰나요?','사유가 실업급여를 좌우합니다. 회사 권유로 그만두면서 "개인사정"이라고 적으면 자발적 퇴사로 처리될 수 있습니다.','/blog/resignation-letter-guide','사유별 쓰는 법과 양식')]
qa='<section class="sc qa"><div class="qa__s"><h2 class="sc__h">검색해서 온 질문,<br>먼저 짧게 답합니다</h2><p class="sc__p">많이 찾는 질문만 모았습니다. 근거와 예외는 각 글에 있습니다.</p><div class="qa__f">'+''.join(f'<button type="button" data-c="{c}" aria-pressed="{"true" if c=="all" else "false"}">{n}</button>' for c,n in [('all','전체'),('서류','서류'),('시험','시험'),('면접','면접'),('퇴사','퇴사')])+'</div></div><div>'+''.join(f'<div class="q{" on" if i==0 else ""}" data-c="{c}"><h3 style="margin:0"><button type="button" aria-expanded="{"true" if i==0 else "false"}">{q}</button></h3><div class="q__a"><div><p>{a}</p><a href="{u}">{l}</a></div></div></div>' for i,(c,q,a,u,l) in enumerate(QA))+'</div></section>'
T=[('resume-builder','이력서 만들기'),('career-description','경력기술서'),('star','STAR 경험 정리'),('timer','1분 자기소개 타이머'),('interview-question-picker','면접 질문 뽑기'),('salary','연봉 실수령액'),('unemployment-benefit','실업급여'),('severance','퇴직금'),('annual-leave','연차'),('resignation-letter','사직서 양식'),('employment-certificate','재직·경력증명서'),('pdf-merge','PDF 합치기'),('dday','디데이')]
tl='<section class="tl"><div class="sc"><h2 class="sc__h">자소서, 여기 붙여 보세요</h2><p class="sc__p">글자수를 바로 셉니다. 쓴 내용은 이 화면 밖으로 나가지 않습니다.</p><div class="tl__g"><div class="wc"><label for="wct">500자 항목 기준</label><textarea id="wct">저는 고객이 두 번 묻지 않게 하는 사람입니다. 카페에서 일하며 자주 들어온 질문을 모아 안내판을 새로 만들었습니다.</textarea><div class="wc__b"><i></i></div><div class="wc__r"><b id="wca">0자</b><span id="wcs"></span></div></div><div class="tg">'+''.join(f'<a href="/tools/{u}">{n}</a>' for u,n in T)+'<a class="more" href="/tools">도구 전체 보기</a></div></div></div></section>'
C=[('samsung','삼성전자'),('sk-hynix','SK하이닉스'),('hyundai','현대자동차'),('lg','LG전자'),('kia','기아'),('naver','네이버'),('kakao','카카오'),('posco','포스코'),('cj','CJ'),('lotte','롯데'),('toss','토스')]
row=lambda h:''.join(f'<a href="/company/{u}"{h}>{n}</a>' for u,n in C)
co='<section class="co"><div class="sc"><h2 class="sc__h">어디에 지원하나요?</h2><p class="sc__p">회사별로 전형 방식과 준비할 것을 정리했습니다.</p></div><div class="co__r">'+row('')+row(' aria-hidden="true" tabindex="-1"')+'</div></section>'
n_blog=len([f for f in os.listdir(S+'blog') if f.endswith('.html') and f!='index.html']);n_tool=len([f for f in os.listdir(S+'tools') if f.endswith('.html')])
faq=json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>',s).group(1))['mainEntity']
ab=f'''<section class="sc ab" style="padding-top:0"><h2 class="sc__h">15년차 인사담당자가<br>지원자 반대편에서 씁니다</h2><div><p>서류를 고르고 면접을 진행하는 쪽에서 무엇을 보는지 풀어 씁니다. 지금까지 글 {n_blog}편과 도구 {n_tool}개를 만들었습니다.</p><p>확정된 제도와 추진 중인 내용을 나눠 적고, 확인하지 못한 커트라인은 비공식이라고 밝힙니다. 특정 회사의 내부 정보는 쓰지 않습니다. <a href="/editorial-policy">글을 만드는 기준</a></p></div></section>
<section class="sc qa" style="padding-top:0"><div class="qa__s"><h2 class="sc__h" style="font-size:clamp(1.9rem,3.2vw,2.8rem)">자주 묻는 질문</h2></div><div>'''+''.join(f'<div class="q" data-c="faq"><h3 style="margin:0"><button type="button" aria-expanded="false">{x["name"]}</button></h3><div class="q__a"><div><p style="margin-bottom:26px">{x["acceptedAnswer"]["text"]}</p></div></div></div>' for x in faq)+'</div></section>'
en=f'<section class="en"><img src="/assets/home/kv-watch.webp" width="280" height="280" alt="" loading="lazy"><img src="/assets/home/kv-calendar.webp" width="280" height="280" alt="" loading="lazy"><img src="/assets/home/kv-mic.webp" width="280" height="280" alt="" loading="lazy"><div class="sc"><h2 class="sc__h">무엇부터 할지 모르겠다면 40문항으로 정하세요</h2><p class="sc__p">5~10분이면 약한 영역이 나옵니다.</p><div class="en__a"><a class="pill" href="/diagnosis" data-e="home_go">무료로 진단하기{AR}</a><a class="pill pill--w" href="/career">취업 준비 순서 보기</a></div></div></section>'
main='<main class="hv">'+'\n'.join([kv,dmh,dm,gc,qa,tl,co,ab,en])+'\n</main>'
i=s.find('<main');j=s.find('</main>')+7;k=s.find('<footer class="footer">')
s=s[:i]+main+'\n'+s[k:]
s=re.sub(r'\s*<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>','',s)
s=re.sub(r'<link[^>]+(IBM\+Plex|pretendardvariable)[^>]*>\s*','',s)
F='<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />\n  '
s=re.sub(r'<link rel="stylesheet" href="/assets/(home|hv)\.[0-9a-f]+\.css" />',f'<link rel="preload" as="image" href="/assets/home/kv-calendar.webp" fetchpriority="high" />\n  {F}<link rel="stylesheet" href="{CSS}" />',re.sub(r'<link rel="preload" as="image"[^>]*>\s*','',s),1)
s=re.sub(r'<body[^>]*>','<body class="home top">',s,1)
s=re.sub(r'<script src="/assets/hv\.[^>]*></script>\s*','',s)
i=s.rfind('</body>');s=s[:i]+f'<script src="{JS}" defer></script>\n'+s[i:]
for u in set(re.findall(r'href="(/[^"#?]*)',main)):
    if u.startswith('/assets') or u=='/':continue
    if not(os.path.exists(S+u[1:]+'.html') or os.path.exists(S+u[1:]+'/index.html')): print('MISSING',u)
open(S+'index.html','w',encoding='utf-8').write(s);print(len(s),n_blog,n_tool,CSS,JS)
