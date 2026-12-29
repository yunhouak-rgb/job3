import re,os,sys,json,html
sys.argv=[sys.argv[0],sys.argv[1]]; src=open('/home/claude/work/re/build.py',encoding='utf-8').read()
R=sys.argv[1]; os.chdir(R); A=json.load(open('/home/claude/work/re/assets.json'))
ns={'re':re,'html':html,'E':html.escape}
exec(src[src.index('# ---------- 판매 연결'):src.index("NOF=set(")],ns); birth,quiz,DQ1,DQ17,SAJU,NY,D_S,D_N=[ns[k] for k in 'birth quiz DQ1 DQ17 SAJU NY D_S D_N'.split()]
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def ul(l): return '<ul>'+''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in l)+'</ul>'
def chk(l):
    for h,_ in l: assert os.path.exists(h.split('#')[0].strip('/')+'.html'),h
def head(s,t,d,url):
    s=re.sub(r'<title>[^<]*</title>',f'<title>{t} | 좋은 취업</title>',s,count=1)
    s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+d,s,count=1)
    s=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+t+' | 좋은 취업',s,count=1)
    s=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+d,s,count=1)
    return s
APTADD='''h+=\'<div id="aptLuck" style="padding:22px 0 0;margin-top:22px;border-top:1px solid var(--gray-200)"><b style="font-size:1.12rem;letter-spacing:-.02em">다음 지원은 몇 월에 몰아서 할까요</b><p style="font-size:.95rem;margin:4px 0 12px;color:var(--text-sub)">생일을 넣으면 2027년 합격운이 강한 달 수와 첫 번째 달이 무료로 나옵니다. 재미로 보는 콘텐츠입니다.</p><a href="/tools/job-saju" onclick="aEv(\\'apt_to_saju\\')" style="font-weight:700;color:var(--gold);border-bottom:2px solid">2027 합격 달력 보기</a></div>\'; '''
FAQJ=lambda q:json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]},ensure_ascii=False)
FAQH=lambda q:'<div class="faq">'+''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in q)+'</div>'
def main_(s,m): a=s.index('<main'); b=s.index('</main>')+7; return s[:a]+m+s[b:]
FJ=f'<script src="{A["FJS"]}" defer></script>\n'
# ================= 메인
s=rd('index.html')
D='취업 준비, 지금 상황만 고르면 할 일이 나옵니다. 인적성검사 문제 100제, 2027 취업운, 취업 준비도 진단, 면접 복기까지 가입 없이 무료로 시작하세요.'
s=head(s,'취업 준비 사이트 · 인적성검사 문제·취업운·진단 무료','%s'%D,'/')
def btn(i,t,on=False): return f'<button class="hm__b" type="button" id="b-{i}" aria-expanded="{"true" if on else "false"}" aria-controls="p-{i}">{t}</button>'
def pn(i,c,on=False): return f'<section class="hm__p{" on" if on else ""}" id="p-{i}" aria-labelledby="b-{i}">{c}</section>'
strip=lambda w:re.sub(r'<p class="fn__t">.*?</p><p>.*?</p>','',w,count=1,flags=re.S)
cal='<div class="hm__cal" role="img" aria-label="1999년 5월 12일생 예시. 합격운이 강한 달은 1월, 11월, 12월">'+''.join(f'<span{" class=s" if n in(1,11,12) else ""}>{n}</span>' for n in range(1,13))+'</div><p style="font-size:.92rem;margin-bottom:20px">1999년 5월 12일생 예시. 합격운이 강한 달은 1월·11월·12월입니다.</p>'
uid=lambda w,i:w.replace('id="jb-fn"',f'id="fn-{i}"')
P={'write':uid(DQ1('취업 준비도 진단, 첫 질문'),'w')+ul([('/cover-letter-examples','항목별·직무별 자소서 예시'),('/tools/resume-builder','이력서 만들기')]).replace('<ul>','<ul class="hm__ls">'),
'exam':uid(quiz(0),'e')+ul([('/ncs','NCS 문제 40제'),('/personality-test','인성검사 모의테스트')]).replace('<ul>','<ul class="hm__ls">'),
'after':'<p class="hm__k">면접 복기 테스트</p><p class="hm__t">기억이 남아 있는 오늘,\n막힌 질문부터 적어 두세요.</p><p style="margin-bottom:22px">합격 시그널 12가지를 하나씩 해석하고, 막힌 답 하나를 그 자리에서 고쳐 봅니다. 네 영역 점수까지 무료입니다.</p><div class="fn" data-k="review" style="margin:0"><a class="fn__go" href="/tools/interview-review">복기 시작</a></div>'+ul([('/blog/interview-atmosphere-signal','면접 합격 시그널, 무엇을 믿어도 되나'),('/blog/final-interview-pass-rate','최종면접 합격률')]).replace('<ul>','<ul class="hm__ls">'),
'wait':'<p class="hm__k">2027 합격 달력</p><p class="hm__t">결과를 바꿀 수는 없어도\n다음에 몰아서 지원할 달은 정할 수 있습니다.</p>'+cal+uid(strip(birth('x','y',SAJU,'home-wait','내 달력 보기')),'t')+ul([('/blog/document-result-notification','서류 결과 언제 나올까')]).replace('<ul>','<ul class="hm__ls">'),
'leave':'<p class="hm__k">2027 이직운</p><p class="hm__t">서류는 나가기 전에,\n옮길 시기는 정하고 나서.</p>'+uid(strip(birth('x','y',NY,'home-leave','이직운 보기')),'l')+ul([('/blog/separation-certificate-guide','이직확인서 처리 조회·발급 요청'),('/blog/employment-certificate-guide','퇴직증명서 발급'),('/tools/unemployment-benefit','실업급여 계산기')]).replace('<ul>','<ul class="hm__ls">')}
S=[('write','서류를 쓰고 있어요'),('exam','인적성이 코앞이에요'),('after','면접을 보고 왔어요'),('wait','결과를 기다려요'),('leave','퇴사·이직을 준비해요')]
hero='<section class="hm"><div class="container"><h1>취업 준비, 지금 어디쯤인가요?</h1><div class="hm__g">'+''.join(btn(i,t,i=='wait')+pn(i,P[i],i=='wait') for i,t in S)+'</div></div></section>'
pc=lambda d:round(d/45*100,2)
bars=[('롯데','/company/lotte',3,2,'3월 4일부터','#8fa0ff'),('삼성','/company/samsung',9,8,'3월 10~17일',''),('SK하이닉스','/company/sk-hynix',9,14,'3월 10~23일',''),('CJ','/company/cj',17,15,'3월 18일~4월 1일',''),('기아','/company/kia',31,13,'4월 1~13일','')]
sched='<section class="hs"><div class="container"><div class="hs__h"><h2>2027 상반기 공채는 대부분 발표 전.<br>2026년에는 3월 첫 주에 열렸습니다.</h2><a href="/blog/hiring-schedule-2027-first-half">기업별 공채 일정 전체</a></div>'+''.join(f'<div class="hs__r"><a href="{h}">{n}</a><div class="hs__l"><i style="left:{pc(a)}%;width:{pc(w)}%;{"background:"+c if c else ""}"></i><em style="{"left:"+str(round(pc(a+w)+1.2,2))+"%" if a<28 else "right:"+str(round(100-pc(a)+1.2,2))+"%"}">{d}</em></div></div>' for n,h,a,w,d,c in bars)+'<p>2026년 상반기 신입 공채 서류 접수 기준. 롯데는 시작일만 표시했습니다. 하반기 일정은 <a href="/schedule-2026-h2" style="text-decoration:underline">2026 하반기 공채 일정표</a>에 있습니다.</p></div></section>'
C1=[('/blog/document-result-notification','서류 결과 언제 나올까'),('/blog/final-interview-pass-rate','최종면접 합격률'),('/blog/interview-atmosphere-signal','면접 합격 시그널과 순서 의미'),('/cover-letter-examples','항목별 자소서 예시 모음'),('/blog/after-final-offer-guide','최종합격 후 입사일 조정'),('/blog/desired-salary-writing','신입 희망연봉 기재 방법')]
C2=[('/aptitude','인적성검사 문제 무료 100제'),('/ncs','NCS 문제 무료 40제'),('/personality-test','인성검사 모의테스트'),('/blog/aptitude-test-question-types','인적성검사 문제 유형'),('/blog/toeic-score-for-job','토익 점수 기준'),('/blog/korean-history-exam-2027','한국사능력검정시험 일정 2027')]
C3=[('/blog/separation-certificate-guide','이직확인서 처리 조회·발급'),('/blog/employment-certificate-guide','퇴직증명서 발급·양식'),('/blog/resignation-letter-guide','사직서 쓰는 법'),('/tools/resume-builder','무료 이력서 만들기'),('/tools/salary','연봉 실수령액 계산기'),('/tools/word-count','자소서 글자수 세기')]
for c in(C1,C2,C3): chk(c)
lists=f'<section class="section" style="padding:72px 0 30px"><div class="container lk lk--3"><div><h2><a href="/career">취업</a></h2>{ul(C1)}<a class="more" href="/career">취업 준비 순서대로 보기</a></div><div><h2><a href="/tests">시험·테스트</a></h2>{ul(C2)}<a class="more" href="/tests">무료 테스트 전체</a></div><div><h2><a href="/tools">도구</a></h2>{ul(C3)}<a class="more" href="/tools">도구 전체</a></div></div></section>'
FQ=[('취업 준비는 어디서부터 시작해야 하나요?','지금 단계부터 정하면 됩니다. 지원할 곳이 정해지지 않았다면 직무를 먼저 고르고, 서류 단계라면 자소서 공통 문항, 서류를 냈다면 인적성과 면접을 준비합니다. 순서가 막막하면 40문항 취업 준비도 진단으로 약한 영역부터 확인하세요.'),
('인적성검사 문제를 무료로 풀 수 있나요?','네. 언어논리·수리논리·추리·자료해석 25문항씩 모두 100문제를 가입 없이 풀 수 있고, 답을 고르면 영역별 점수와 해설이 나옵니다. NCS 40문제와 인성검사 모의테스트도 무료입니다.'),
('2027 상반기 공채 일정은 언제 나오나요?','2026년 12월 28일 기준으로 삼성·SK하이닉스·현대자동차·기아·LG전자·포스코·CJ는 아직 발표 전입니다. 2026년 상반기에는 롯데 3월 4일, 삼성과 SK하이닉스 3월 10일, CJ 3월 18일, 기아 4월 1일에 접수를 시작했습니다.'),
('취업운은 정확한가요?','재미로 보는 콘텐츠이며 합격 여부를 예측하지 않습니다. 생년월일로 계산한 달별 흐름을 지원 계획을 세우는 참고용으로만 쓰세요.'),
('무료와 유료는 무엇이 다른가요?','글, 계산기, 테스트 문제와 기본 결과는 무료입니다. 인적성 4주 계획, 13개월 합격 달력, 진단의 문항별 처방처럼 결과를 더 자세히 풀어 주는 리포트만 유료이고, 원할 때 한 번 결제합니다.')]
guide='<section class="section" style="padding-top:44px"><div class="container"><h2 style="font-size:1.6rem;letter-spacing:-.04em;margin-bottom:14px">취업 준비, 이 순서로 하면 덜 헤맵니다</h2><div style="max-width:46em"><p style="margin-bottom:14px"><b>1. 직무와 회사를 정합니다.</b> 직무가 흐릿하면 <a href="/job-test" style="color:var(--gold);font-weight:600">직무 추천 테스트</a>로 후보를 좁히고, <a href="/company-analysis" style="color:var(--gold);font-weight:600">기업별 채용 정보</a>에서 전형과 일정을 확인합니다.</p><p style="margin-bottom:14px"><b>2. 자소서 공통 문항을 먼저 씁니다.</b> 지원동기·성장과정·직무역량 초안이 있으면 공고가 떴을 때 회사에 맞게 고치기만 하면 됩니다. <a href="/cover-letter" style="color:var(--gold);font-weight:600">자소서 쓰는 법</a>에 항목별로 정리했습니다.</p><p style="margin-bottom:14px"><b>3. 서류를 내기 전부터 인적성을 풉니다.</b> 2026년 상반기 삼성은 3월 17일에 접수를 마감하고 4월 25~26일에 GSAT를 치렀습니다. 접수 뒤 남는 시간은 한 달 남짓입니다.</p><p style="margin-bottom:14px"><b>4. 면접은 말로 연습하고, 끝나면 바로 복기합니다.</b> <a href="/daily-question" style="color:var(--gold);font-weight:600">면접 예상 질문 100개</a>로 소리 내어 답하고, 면접 당일에 <a href="/tools/interview-review" style="color:var(--gold);font-weight:600">막힌 질문을 적어 두세요</a>.</p></div><h2 style="font-size:1.6rem;letter-spacing:-.04em;margin:52px 0 14px">자주 묻는 질문</h2>'+FAQH(FQ)+'</div></section>'
JS="<script>(function(){var b=[].slice.call(document.querySelectorAll('.hm__b')),p=[].slice.call(document.querySelectorAll('.hm__p'));b.forEach(function(x,i){x.addEventListener('click',function(){b.forEach(function(y,j){y.setAttribute('aria-expanded',i===j);p[j].classList.toggle('on',i===j);});if(typeof gtag!=='undefined')gtag('event','home_stage',{stage:x.id.slice(2)});if(innerWidth<769)setTimeout(function(){window.scrollTo({top:x.getBoundingClientRect().top+scrollY-78,behavior:'smooth'});},30);});});})();</script>"
s=main_(s,'<main>\n'+hero+'\n'+sched+'\n'+lists+'\n'+guide+'\n</main>\n'+JS)
s=re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema\.org", "@type": "FAQPage".*?</script>',lambda _:'<script type="application/ld+json">'+FAQJ(FQ)+'</script>',s,count=1,flags=re.S)
s=re.sub(r'\n?<style>\.home-tools-grid.*?</style>','',s,count=1,flags=re.S)
s=re.sub(r'<link rel="stylesheet" href="/assets/home2\.css[^"]*" />',f'<link rel="stylesheet" href="{A["HOME"]}" />\n  <script>document.documentElement.className+=" js"</script>',s,count=1)
s=re.sub(r'const observer=new IntersectionObserver.*?observer\.observe\(el\)\);','',s,count=1,flags=re.S)
if A['FJS'] not in s: s=s.replace('</body>',FJ+'</body>',1)
s=s.replace('취업 준비의 흐름을 잡아주는 무료 진단과 콘텐츠 사이트','인적성검사 문제, 취업운, 취업 준비도 진단과 자소서·면접 가이드를 제공하는 취업 준비 사이트')
wr('index.html',s)
# ================= 허브 공통(about 기반)
def hub(path,name,t,d,main,faq=None):
    s=rd('about.html'); s=head(s,t,d,path); s=s.replace('https://jobok.co.kr/about','https://jobok.co.kr'+path)
    s=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"AboutPage".*?</script>',lambda _:'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":name,"url":"https://jobok.co.kr"+path,"description":d,"inLanguage":"ko-KR"},ensure_ascii=False)+'</script>'+(f'\n  <script type="application/ld+json">{FAQJ(faq)}</script>' if faq else ''),s,count=1)
    s=s.replace('"name": "소개", "item"',f'"name": "{name}", "item"')
    if 'property="og:description"' not in s: s=s.replace('<meta property="og:type"',f'<meta property="og:description" content="{d}" />\n  <meta property="og:type"',1)
    s=main_(s,main)
    if 'class="fn' in main and A['FJS'] not in s: s=s.replace('</body>',FJ+'</body>',1)
    wr(path.strip('/')+'.html',s)
HH=lambda l,h,p:f'<div class="hub-header"><div class="container"><div class="hub-header__label">{l}</div><h1 class="hub-header__title">{h}</h1><p class="hub-header__desc">{p}</p></div></div>'
col=lambda h,t,p,l,m=None:(chk(l),f'<div><h2>{"<a href=%r>%s</a>"%(h,t) if h else t}</h2><p>{p}</p>{ul(l)}'+(f'<a class="more" href="{h}">{m}</a>' if m else '')+'</div>')[1].replace("href='","href=\"").replace("'>","\">")
CF=[('취업 준비 기간은 보통 얼마나 걸리나요?','지원 시기에 맞춰 거꾸로 세는 편이 정확합니다. 2026년에는 주요 기업 신입 공채 접수가 3월과 9월에 몰렸으므로, 자소서 공통 문항은 접수 한 달 전, 인적성은 시험 한 달 전까지 시작하는 것을 권합니다.'),
('자소서와 면접 중 무엇을 먼저 준비해야 하나요?','서류 접수 전이라면 자소서가 먼저입니다. 다만 자소서에 쓸 경험을 상황·과제·행동·결과로 정리해 두면 면접 답변에도 그대로 쓸 수 있습니다.'),
('서류에서 계속 떨어지면 무엇부터 고쳐야 하나요?','지원한 직무에 맞는 경험이 첫 문단에 보이는지부터 확인하세요. 40문항 취업 준비도 진단을 하면 자기 이해, 기업·직무, 자소서, 면접, 멘탈 가운데 먼저 고칠 영역이 나옵니다.')]
hub('/career','취업 준비','취업 준비 방법 총정리 (자소서·면접·공채 일정 순서대로)','취업 준비 방법을 순서대로 정리했습니다. 자소서 쓰는 법과 예시, 면접 질문과 합격 시그널, 2027 공채 일정까지 지금 단계에 맞는 글부터 보세요.',
'<main>'+HH('취업','취업 준비 방법, 순서대로','자소서, 면접, 공채 일정을 단계별로 모았습니다. 지금 막힌 곳부터 골라 보세요.')
+'<section class="section" style="padding-top:20px"><div class="container lk">'
+col('/company-analysis','공채 일정과 기업','접수가 열리기 전에 회사별 전형과 시기를 확인합니다.',[('/blog/hiring-schedule-2027-first-half','2027 상반기 공채 일정'),('/company/samsung','삼성전자 채용 일정·GSAT'),('/company/sk-hynix','SK하이닉스 채용 일정·SKCT'),('/company/hyundai','현대자동차 채용 일정·HMAT'),('/company/lg','LG전자 채용 일정'),('/company/lotte','롯데 채용 일정'),('/schedule-2026-h2','공채 준비 월별 일정표')],'공채·기업 전체')
+col('/cover-letter','자소서','공통 문항 초안을 먼저 쓰고 회사별로 고칩니다.',[('/cover-letter-examples','항목별·직무별 자소서 예시 모음'),('/blog/cover-letter-motivation-examples','지원동기 예시'),('/blog/cover-letter-growth-process-guide','성장과정 쓰는 법'),('/blog/personality-strengths-weaknesses','성격의 장단점 예시'),('/blog/cover-letter-length','자소서 분량'),('/blog/cover-letter-opening','첫 문장 예시'),('/tools/star','STAR 경험 정리 도구')],'자소서 글 전체')
+col('/interview','면접','질문을 외우지 말고 소리 내어 답해 봅니다.',[('/daily-question','면접 예상 질문 100개'),('/blog/interview-1min-selfintro','1분 자기소개'),('/blog/interview-last-words-examples','마지막 한마디 예시'),('/blog/interview-arrival-time','면접 도착 시간'),('/blog/ai-interview-guide','AI 면접 준비'),('/tools/interview-question-picker','예상질문 랜덤 뽑기'),('/tools/interview-review','면접 복기 테스트')],'면접 글 전체')
+col(None,'결과 발표와 그 다음','기다리는 동안 확인할 것과 합격 뒤에 할 일입니다.',[('/blog/document-result-notification','서류 결과 언제 나올까'),('/blog/interview-atmosphere-signal','면접 합격 시그널과 순서 의미'),('/blog/final-interview-pass-rate','최종면접 합격률'),('/blog/interview-result-notification','면접 결과 발표'),('/blog/reapply-after-rejection','탈락한 회사 재지원'),('/blog/after-final-offer-guide','최종합격 후 입사일 조정'),('/blog/desired-salary-writing','신입 희망연봉 기재 방법')])
+'</div><div class="container">'+birth('지원서를 몰아 넣을 달,<br>먼저 정해 두세요',D_S,SAJU,'hub-career')+'<h2 style="font-size:1.6rem;letter-spacing:-.04em;margin:20px 0 14px">자주 묻는 질문</h2>'+FAQH(CF)+'</div></section></main>',CF)
row=lambda l:(chk([(h,0) for h,_,_ in l]),'<div class="rows">'+''.join(f'<a href="{h}"><b>{t}</b><span>{d}</span></a>' for h,t,d in l)+'</div>')[1]
hub('/tests','무료 취업 테스트','무료 취업 테스트 모음 (취업 진단·인적성 100제·NCS·인성검사)','가입 없이 바로 하는 무료 취업 테스트입니다. 취업 준비도 진단, 인적성 100제, NCS 40제, 인성검사, 직업적성테스트, 면접 복기를 목적별로 고르세요.',
'<main>'+HH('진단','무료 취업 테스트 모음','가입 없이 바로 시작합니다. 무엇부터 할지 모르겠다면 아래 첫 질문에 답해 보세요.')
+'<section class="section" style="padding-top:0"><div class="container"><div style="max-width:720px;margin-bottom:56px">'+DQ1()+'</div>'
+'<h2 class="section-label">시험 준비</h2>'+row([('/aptitude','인적성 100제','언어논리·수리논리·추리·자료해석 25문항씩. 영역별 점수와 해설'),('/ncs','NCS 40제','의사소통·수리·문제해결·자원관리·조직이해'),('/personality-test','인성검사 모의테스트','40문항, 응답 일관성과 과장 응답 점검')])
+'<h2 class="section-label" style="margin-top:56px">지원과 면접</h2>'+row([('/diagnosis','취업 준비도 진단','40문항으로 다섯 영역 가운데 약한 곳 찾기'),('/tools/job-saju','2027 취업 사주','생일로 보는 합격운 강한 달. 첫 번째 달은 무료'),('/tools/job-fortune','오늘의 취업운','서류운·면접운·합격운과 오늘 할 일'),('/tools/interview-review','면접 복기 테스트','합격 시그널 12가지 해석, 막힌 답 고치기'),('/tools/checklist','자소서 제출 전 자가진단','빠진 것 없는지 20개 항목 점검')])
+'<h2 class="section-label" style="margin-top:56px">직무와 성향</h2>'+row([('/job-test','직무 추천 테스트','10문항으로 맞는 직무 찾기'),('/tools/career-interest-test','직업적성테스트','홀랜드 흥미 6유형 36문항'),('/worker-type','직장인 유형 테스트','20문항, 16가지 동물 캐릭터'),('/tools/mbti-job','MBTI 직업 추천','16유형별 어울리는 직무와 버거운 환경'),('/tools/burnout','번아웃 테스트','15문항 자가진단')])
+'</div></section></main>')
# ================= 도구
s=rd('tools.html'); g=lambda *l:list(l)
T='취업·퇴사 도구 모음 (이력서·계산기·증명서 양식 무료)'; D='이력서 만들기, 자소서 글자수 세기, 연봉 실수령액·실업급여·퇴직금 계산기, 사직서와 경력증명서 양식까지. 취업과 퇴사에 필요한 도구를 가입 없이 무료로 쓰세요.'
s=head(s,T,D,'/tools')
M='<main>'+HH('도구','취업·퇴사 도구 모음','쓰고, 계산하고, 떼는 일을 한곳에 모았습니다. 가입 없이 바로 쓸 수 있습니다.')+'<section class="section" style="padding-top:20px"><div class="container"><div class="lk">'
def bl(i,t,p,l): chk(l); return f'<div id="{i}" style="scroll-margin-top:84px"><h2>{t}</h2><p>{p}</p>{ul(l)}</div>'
M+=bl('make','지원 서류 만들기','빈칸을 채우면 PDF·워드로 저장됩니다.',[('/tools/resume-builder','무료 이력서 만들기'),('/tools/cover-letter-form','자기소개서 양식'),('/tools/career-description','경력기술서 작성'),('/tools/word-count','자소서 글자수 세기'),('/tools/keyword','자소서 표현 분석기'),('/tools/star','STAR 경험 정리'),('/tools/checklist','자소서 제출 전 자가진단'),('/tools/civil-servant-kit','공무원 자소서·면접 템플릿')])
M+=bl('calc','급여·퇴직 계산하기','세전 금액만 알면 바로 나옵니다.',[('/tools/salary','연봉 실수령액 계산기'),('/tools/raise','연봉 인상률 계산기'),('/tools/unemployment-benefit','실업급여 계산기'),('/tools/severance','퇴직금 계산기'),('/tools/retirement-income-tax-calculator','퇴직소득세 계산기'),('/tools/annual-leave','연차 계산기'),('/tools/annual-leave-pay','연차수당 계산기'),('/tools/weekly-holiday-pay','주휴수당 계산기'),('/tools/overtime-pay','연장근로수당 계산기'),('/tools/minimum-wage','최저임금·시급 계산기'),('/tools/social-insurance','4대보험 계산기'),('/tools/freelancer-tax','3.3% 계산기'),('/tools/parental-leave-pay','육아휴직 급여 계산기'),('/tools/year-end-tax-calculator','연말정산 계산기 2027'),('/tools/career-length','경력 계산기')])
M+=bl('leave','퇴사·서류','발급 방법과 양식을 같이 둡니다.',[('/blog/separation-certificate-guide','이직확인서 처리 조회·발급 요청'),('/blog/employment-certificate-guide','퇴직증명서 발급'),('/tools/employment-certificate','재직·경력증명서 양식'),('/tools/resignation-letter','사직서 양식'),('/blog/resignation-letter-guide','사직서 쓰는 법'),('/tools/resignation-checklist','퇴사 체크리스트'),('/tools/handover','인수인계서 양식'),('/blog/unemployment-benefit-how-to-apply','실업급여 신청방법'),('/labor','퇴사·서류 글 전체')])
M+=bl('office','회사 문서와 PDF','파일은 내 브라우저에서만 처리됩니다.',[('/tools/work-log','업무일지·주간업무보고'),('/tools/meeting-minutes','회의록 양식'),('/tools/trip-report','출장보고서 양식'),('/tools/incident-report','시말서·경위서 양식'),('/tools/leave-request','휴가신청서 양식'),('/tools/labor-contract','근로계약서 양식'),('/tools/payslip','급여명세서 양식'),('/tools/pdf-merge','PDF 합치기'),('/tools/pdf-split','PDF 분할'),('/tools/pdf-compress','PDF 용량 줄이기'),('/tools/pdf-page-edit','PDF 페이지 삭제·회전'),('/tools/pdf-to-jpg','PDF JPG 변환'),('/tools/jpg-to-pdf','JPG PDF 변환')])
M+=bl('practice','면접·시험 연습','시간을 재면서 연습합니다.',[('/aptitude','인적성 100제'),('/ncs','NCS 40제'),('/tools/interview-question-picker','면접 예상질문 뽑기'),('/tools/timer','1분 자기소개 타이머'),('/tools/interview-review','면접 복기 테스트'),('/tools/dday','취업 D-day 계산기'),('/tests','무료 테스트 전체')])
M+=bl('luck','운세','재미로 보는 콘텐츠입니다.',[('/tools/job-fortune','오늘의 취업운'),('/tools/job-saju','취업 사주 2027'),('/tools/new-year-job-luck-2027','2027 신년 직장운·이직운'),('/tools/new-year-fortune-2027','2027 신년운세'),('/tools/ilju-calculator','일주 계산기'),('/tools/zodiac-calculator','띠 계산기')])
M+='</div></div></section></main>'
s=main_(s,M); wr('tools.html',s)
# ================= 제목·H1 보강(내용은 그대로)
def h1(f,t=None,d=None,h=None):
    s=rd(f)
    if t: s=head(s,t,d or re.search(r'<meta name="description" content="([^"]*)',s).group(1),'')
    if h: s=re.sub(r'(<h1[^>]*>)[^<]*',lambda m:m.group(1)+h,s,count=1)
    wr(f,s)
h1('cover-letter.html','자소서 쓰는 법 총정리 (항목별·직무별 가이드)',None,'자소서 쓰는 법, 뽑는 사람의 기준으로')
h1('interview.html',None,None,'면접 준비 방법, 뽑는 사람의 기준으로')
h1('company-analysis.html','기업별 채용 정보·공채 일정 (전형·인적성·기업분석)','삼성·SK하이닉스·현대차·LG·롯데 등 기업별 채용 일정과 전형, 인적성, 기업분석 방법을 모았습니다. 공기업·공무원 시험과 자격증 정보도 함께 보세요.','기업별 채용 정보와 공채 일정')
h1('labor.html',None,None,'퇴사·실업급여·증명서 서류 정리')
h1('mind-care.html',None,None,'취업 준비 마음관리')
h1('tools/new-year-job-luck-2027.html','2027 신년운세 직장운·이직운 무료 (월별 이직·승진·연봉운)','생년월일로 2027 정미년 직장운과 이직운을 봅니다. 옮기기 좋은 달, 승진·연봉운이 강한 달을 월별로 정리했고 1~3월은 무료입니다.','2027 직장운·이직운')
# 사이트맵
m=rd('sitemap.xml')
if '/career</loc>' not in m: m=m.replace('  <url>\n    <loc>https://jobok.co.kr/tests</loc>','  <url>\n    <loc>https://jobok.co.kr/career</loc>\n    <lastmod>2026-12-29</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>\n  <url>\n    <loc>https://jobok.co.kr/tests</loc>',1)
for u in ['','tools','tools/new-year-job-luck-2027','company-analysis']: m=re.sub(r'(<loc>https://jobok\.co\.kr/'+u+r'</loc>\s*<lastmod>)[^<]*',r'\g<1>2026-12-29',m)
assert '/career</loc>' in m; wr('sitemap.xml',m); 
f='aptitude.html';s=rd(f);a="aEv('apt_paywall_view',{weak:w1?w1.a:''});";assert s.count(a)==1
s=s.replace(a,APTADD+a);wr(f,s)
s=rd('diagnosis.html');s=re.sub(r'#c4871a','#1F3BFF',s,flags=re.I);s=re.sub(r'#fdf8f0|#fffbeb(?=;border)','#eef0ff',s,flags=re.I);wr('diagnosis.html',s);print('ok')
