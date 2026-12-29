import re,glob,os,sys,json,hashlib,html,collections
R=sys.argv[1]; os.chdir(R); H=os.path.dirname(os.path.abspath(__file__)) if False else '/home/claude/work/re'
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
E=html.escape; st=collections.Counter()
def hsh(n,ext,s):
    p=f'assets/{n}.{hashlib.sha1(s.encode()).hexdigest()[:8]}.{ext}'; wr(p,s); return '/'+p
theme=rd(H+'/theme.css')
SITE=hsh('site','css',rd('assets/site.4842808e.css')+'\n'+theme)
BLOG=hsh('blog','css',rd('assets/blog.bbf5ec26.css')+'\n'+theme)
HOME=hsh('home','css',rd(H+'/home.css')); FJS=hsh('funnel','js',rd(H+'/funnel.js'))
FONT='https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap'
files=[f for f in glob.glob('**/*.html',recursive=True) if not f.startswith(('latpeed','scripts','node_modules','assets'))]
ti={}
for f in files:
    s=rd(f); m=re.search(r'<title>([^<]*)',s); ti['/'+f[:-5]]=html.unescape(m.group(1).split('|')[0].strip()) if m else ''
# ---------- 헤더/푸터
JOB=[('/cover-letter','자소서',[('/cover-letter-examples','항목별 자소서 예시'),('/blog/cover-letter-motivation-examples','지원동기 예시'),('/blog/cover-letter-growth-process-guide','성장과정 쓰는 법'),('/blog/cover-letter-length','자소서 분량'),('/tools/checklist','제출 전 자가진단')]),
('/interview','면접',[('/daily-question','면접 예상 질문 100개'),('/blog/interview-atmosphere-signal','면접 합격 시그널'),('/blog/final-interview-pass-rate','최종면접 합격률'),('/blog/document-result-notification','서류 결과 발표 시기'),('/tools/interview-review','면접 복기 테스트')]),
('/company-analysis','공채·기업',[('/blog/hiring-schedule-2027-first-half','2027 상반기 공채 일정'),('/company/samsung','삼성전자 채용'),('/company/sk-hynix','SK하이닉스 채용'),('/company/hyundai','현대자동차 채용'),('/jobs','기업별 채용 분석')])]
TOOL=[('/tools#make','만들기',[('/tools/resume-builder','이력서 만들기'),('/tools/career-description','경력기술서'),('/tools/word-count','자소서 글자수 세기'),('/tools/resignation-letter','사직서 양식'),('/tools/employment-certificate','재직·경력증명서 양식')]),
('/tools#calc','계산하기',[('/tools/salary','연봉 실수령액'),('/tools/unemployment-benefit','실업급여'),('/tools/severance','퇴직금'),('/tools/annual-leave','연차'),('/tools/career-length','경력 기간')]),
('/labor','퇴사·서류',[('/blog/separation-certificate-guide','이직확인서 조회·발급'),('/blog/employment-certificate-guide','퇴직증명서 발급'),('/blog/resignation-letter-guide','사직서 쓰는 법'),('/blog/unemployment-benefit-how-to-apply','실업급여 신청방법'),('/blog/health-insurance-continuation','퇴사 후 건강보험료')])]
def panel(g): return '<div class="nav-panel"><div class="nav-panel__in">'+''.join(f'<div><strong><a href="{h}">{t}</a></strong>'+''.join(f'<a href="{a}">{b}</a>' for a,b in l)+'</div>' for h,t,l in g)+'</div></div>'
TOP=[('/aptitude','인적성'),('/tools/job-fortune','취업운'),('/tests','진단')]
HEADER='''<header class="site-header">
  <div class="container site-header__inner">
    <a href="/" class="site-logo">좋은 취업</a>
    <nav class="site-nav" aria-label="주 메뉴">
      '''+''.join(f'<a class="nav-top" href="{h}">{t}</a>' for h,t in TOP)+f'''
      <div class="nav-dd"><a href="/career">취업</a>{panel(JOB)}</div>
      <div class="nav-dd"><a href="/tools">도구</a>{panel(TOOL)}</div>
      <button class="nav-menu-btn" type="button" onclick="toggleMenu()" id="menuBtn">☰ 메뉴</button>
    </nav>
  </div>
</header>'''
def mcol(t,h,g): return f'<div><strong><a href="{h}">{t}</a></strong>'+''.join(f'<a href="{a}">{b}</a>' for a,b in g)+'</div>'
MOB='<div class="mobile-menu" id="mobileMenu"><nav class="mm-top" aria-label="모바일 메뉴"><a href="/aptitude">인적성 100제</a><a href="/tools/job-fortune">2027 취업운</a><a href="/tests">진단·테스트</a></nav><nav class="mm-cols" aria-label="분류">'+mcol('취업','/career',[('/cover-letter','자소서'),('/cover-letter-examples','자소서 예시'),('/interview','면접'),('/daily-question','면접 질문'),('/company-analysis','공채·기업'),('/blog/hiring-schedule-2027-first-half','2027 공채 일정')])+mcol('도구','/tools',[('/tools/resume-builder','이력서 만들기'),('/tools/word-count','글자수 세기'),('/tools/salary','연봉 실수령액'),('/tools/unemployment-benefit','실업급여 계산'),('/labor','퇴사·서류'),('/blog/separation-certificate-guide','이직확인서')])+'</nav></div>'
FOOT='''<nav class="footer__nav" aria-label="하단 메뉴">
        <a href="/aptitude">인적성</a><a href="/tools/job-fortune">취업운</a><a href="/tests">진단</a><a href="/career">취업</a><a href="/cover-letter">자소서</a><a href="/interview">면접</a><a href="/company-analysis">공채·기업</a><a href="/tools">도구</a><a href="/labor">퇴사·서류</a><a href="/mind-care">마음관리</a><a href="/fortune">운세</a><a href="https://unse.jobok.co.kr/">무료 사주·신년운세</a><a href="/about">소개</a><a href="/contact">문의</a><a href="/editorial-policy">편집 원칙</a><a href="/privacy">개인정보처리방침</a><a href="/terms">이용약관</a>
      </nav>'''
# ---------- 판매 연결
NOTE='재미로 보는 콘텐츠이며 결과를 예측하지 않습니다. 입력한 생일은 서버로 보내지 않습니다.'
def birth(t,d,to,k,btn='무료로 보기'):
    return f'<aside class="fn" id="jb-fn" data-k="{k}"><p class="fn__t">{t}</p><p>{d}</p><form data-fn="{k}" action="{to}" novalidate><label>생년월일 8자리 (양력)<span class="fn__row" style="margin-top:8px"><input type="text" inputmode="numeric" autocomplete="off" maxlength="10" placeholder="예: 19990512"><button class="fn__go" type="submit">{btn}</button></span></label><p class="fn__err" role="alert"></p></form><p class="fn__note">{NOTE}</p></aside>'
SAJU,NY='/tools/job-saju','/tools/new-year-job-luck-2027'
D_S='2027년에 합격운이 강한 달이 몇 번인지, 첫 번째는 언제인지 무료로 나옵니다.'
D_N='이직·승진·연봉운을 달마다 나눠 봅니다. 1~3월은 무료입니다.'
QS=[('수리논리','10% 소금물 300g과 20% 소금물 200g을 섞으면 농도는?',['12%','14%','15%','16%'],1,'소금 70g, 전체 500g이므로 70 ÷ 500 = 14%입니다.'),
('추리','빈칸에 들어갈 수는?  2, 6, 12, 20, 30, (   )',['40','42','44','46'],1,'차이가 4, 6, 8, 10, 12로 커지므로 30 + 12 = 42입니다.'),
('수리논리','정가 30,000원 상품을 20% 할인한 뒤 다시 10% 할인하면?',['21,000원','21,600원','24,000원','27,000원'],1,'30,000 × 0.8 × 0.9 = 21,600원입니다.'),
('언어논리','다음 중 띄어쓰기가 틀린 것은?',['사과 한 개','열심히 하다','공부 하다','밥을 먹다'],2,"'공부하다'는 한 단어라 붙여 씁니다.")]
def quiz(i,kk='aptitude'):
    a,q,o,c,x=QS[i%4]
    return f'<aside class="fn fn--q" id="jb-fn" data-k="{kk}" data-fq="{c}"><p class="fn__k">바로 한 문제, {a}</p><p class="fn__t">{E(q)}</p><div class="fn__opts">'+''.join(f'<button type="button"><i>{n+1}</i>{E(t)}</button>' for n,t in enumerate(o))+f'</div><p class="fn__ex" data-ex="{E(x)}" aria-live="polite">고르면 바로 채점하고 풀이를 보여 드립니다.</p><a class="fn__go" href="/aptitude">100문제 풀고 약한 영역 찾기</a></aside>'
def diag(n,q,opts,t):
    return f'<aside class="fn fn--q" id="jb-fn" data-k="diagnosis" data-fd="{n}"><p class="fn__k">{t}</p><p class="fn__t">{q}</p><div class="fn__opts">'+''.join(f'<button type="button" data-v="{5-i}"><i>{i+1}</i>{o}</button>' for i,o in enumerate(opts))+'</div><p>답하면 40문항 진단으로 이어집니다. 다섯 영역 가운데 먼저 고칠 곳이 무료로 나옵니다.</p></aside>'
DQ1=lambda t='취업 준비도 진단, 첫 질문':diag(1,'자신의 강점과 약점을 명확하게 설명할 수 있나요?',['매우 잘함','잘함','보통','부족','매우 부족'],t)
DQ17=lambda:diag(17,'자소서 문항의 숨은 의도를 파악하고, 그에 맞게 답할 수 있나요?',['매우 잘할 수 있다','잘할 수 있다','보통이다','어렵다','매우 어렵다'],'내 자소서 점검, 첫 질문')
NOF=set('severance-not-paid wage-arrears-report-guide recommended-resignation-guide employment-contract-not-written incident-report-guide dual-monitor-setup excel-duplicates excel-shortcuts excel-vlookup laptop-slow-fix laptop-wifi-fix office-chair-posture pdf-page-delete-split pdf-size-reduce printer-offline-fix windows-screen-capture job-seeker-laptop-guide kpass-modu-card job-congratulation-gift spouse-childbirth-leave parental-leave-how-to-apply parental-leave-pay-2027 youth-rent-support earned-income-tax-credit-2027 inclusive-wage-system-2026'.split())
def pick(slug,cat,i):
    if slug in NOF: return ''
    if re.search(r'aptitude|gsat|personality-test|seoul-free-study|ai-competency|samsung-electronics|hyundai-motor-prod',slug) and slug!='job-aptitude-test-free': return quiz(i)
    if slug in('job-search-anxiety','final-rejection-recovery','job-aptitude-test-free','job-search-after-graduation','job-search-strategy-beginner','job-search-period','working-while-job-searching','worker-type-compatibility','job-analysis','company-research-method','blind-recruitment','portfolio-guide','interview-pass-fail'): return DQ1()
    if slug=='separation-certificate-guide': return birth('이직확인서를 기다리는 동안,<br>옮길 달을 먼저 봐 두세요',D_N,NY,'move')
    if slug in('resignation-letter-guide','resignation-notice-guide','employment-certificate-guide','career-certificate-guide','voluntary-retirement','retirement-income-tax','severance-pay-eligibility','health-insurance-continuation'): return birth('2027년,<br>옮기기 좋은 달은 언제일까요',D_N,NY,'move')
    if re.search(r'unemployment|national-employment|youth-job-support|youth-voluntary|contract-expiry|tomorrow-learning|national-competency|youth-employment|public-job-support',slug): return birth('지원서를 몰아 넣을 달,<br>먼저 정해 두세요',D_S,SAJU,'apply')
    if slug in('after-final-offer-guide','first-day-at-work-checklist'): return birth('2027년 첫 직장 생활,<br>언제 힘이 실릴까요',D_N,NY,'move')
    if re.search(r'salary|desired|raise|job-change|second-newbie|career-change',slug): return birth('연봉 이야기, 이직 이야기<br>몇 월에 꺼내면 좋을까요',D_N,NY,'move')
    if re.search(r'result|pass-rate|atmosphere|early-exit|pass-fail|reapply|notice-days|thank-you',slug): return birth('결과를 기다리는 동안,<br>다음에 지원할 달을 봐 두세요',D_S,SAJU,'wait')
    if cat=='/labor': return birth('2027년 직장운,<br>몇 월에 힘이 실릴까요',D_N,NY,'work')
    if cat=='/interview': return birth('면접이 몰린 시기,<br>내 합격운은 어떨까요',D_S,SAJU,'interview')
    if cat=='/cover-letter' or 'cover-letter' in slug: return DQ17()
    if cat=='/company-analysis': return birth('공채가 몰리는 3월과 9월,<br>내 합격운도 강할까요',D_S,SAJU,'season')
    return ''
JUMP={'separation-certificate-guide':'처리를 기다린다면, 2027년 옮기기 좋은 달 보기','document-result-notification':'결과를 기다린다면, 2027년 합격운 강한 달 보기','final-interview-pass-rate':'결과를 기다린다면, 2027년 합격운 강한 달 보기','interview-atmosphere-signal':'결과를 기다린다면, 2027년 합격운 강한 달 보기','interview-early-exit':'결과를 기다린다면, 2027년 합격운 강한 달 보기','interview-result-notification':'결과를 기다린다면, 2027년 합격운 강한 달 보기','resignation-letter-guide':'내기 전에, 2027년 옮기기 좋은 달 보기','employment-certificate-guide':'이직을 준비한다면, 2027년 옮기기 좋은 달 보기'}
def cut(s,start,tag='div'):
    d=0
    for m in re.finditer(rf'<{tag}\b[^>]*>|</{tag}>',s[start:]):
        d+= -1 if m.group(0)[1]=='/' else 1
        if d==0: return start+m.end()
    return -1
def drop(s,pat,tag='div'):
    n=0
    while True:
        m=re.search(pat,s)
        if not m: return s,n
        e=cut(s,m.start(),tag)
        if e<0: return s,n
        if re.search(r'<h2|<table',s[m.start():e]): st['guard2']+=1; print('guard2',pat); return s,n
        s=s[:m.start()]+s[e:]; n+=1
EMO=re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B50\uFE0F]+\\s*')
LNK=re.compile(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',re.S)
def short(h,t):
    t=EMO.sub('',re.sub(r'<[^>]+>','',t)).strip(' →\n'); return t
def blog(f,s,idx):
    if '</html>' in s and s[s.index('</html>')+7:].strip().startswith('<h3>'):
        k=s.index('</html>')+7; xt=s[k:].strip(); s=s[:k]+'\n'; q=re.search(r'<div class="inline-tool-box"',s).start(); s=s[:q]+xt+'\n'+s[q:]; st['tailfix']+=1; print('tailfix',f)
    s=s.replace('var(--gray-100);면접관이 많이','var(--gray-100);">면접관이 많이')
    slug=f[5:-5]; cat=re.search(r'post-header__label"><a href="([^"]+)"',s).group(1)
    a=s.find('<main'); b=s.find('</main>'); m=s[a:b]
    # 링크 모으기
    tools=[];rel=[]
    for p,dst in [(r'<div class="related-posts">',rel),(r'<div class="inline-tool-box"',tools),(r'<div class="chip-row"',tools)]:
        while True:
            x=re.search(p,m)
            if not x: break
            e=cut(m,x.start())
            if e<0: st['cutfail']+=1; print('cutfail',f,p); break
            blk=m[x.start():e]
            if re.search(r'<h2|<table|<p\b',blk): st['guard']+=1; print('guard',f,p); g=re.match(r'<div class="[^"]*"[^>]*>\s*(?:<div[^>]*>[^<]*</div>)?\s*(?:<a [^>]*>[^<]*</a>\s*)*',m[x.start():]); dst+=[(h,short(h,t)) for h,t in LNK.findall(g.group(0))]; m=m[:x.start()]+m[x.start()+g.end():]; continue
            if not ('함께 읽으면 좋은 글' in blk and 'civil-servant-cover-letter' in blk and 'civil-servant' not in slug and 'public' not in slug):
                dst+= [(h,short(h,t)) for h,t in LNK.findall(blk)]
            m=m[:x.start()]+m[e:]
    while True:
        x=re.search(r'<div class="hub-banner">(?:(?!<h2|<p\b|<div class="hub-banner">).){0,900}?class="btn btn--gold"[^>]*>[^<]*</a>(?:\s*</div>)?',m,re.S)
        if not x: break
        hb=LNK.findall(x.group(0)+('' if x.group(0).endswith('>') else '>'))
        if hb and hb[-1][0]!='/jobs': tools.append((hb[-1][0],{'/cover-letter-examples':'항목별·직무별 자소서 예시'}.get(hb[-1][0],ti.get(hb[-1][0],''))))
        m=m[:x.start()]+m[x.end():]; st['banner']+=1
    m,k=re.subn(r'(?<!</div>)\n*<a href="[^"]*" class="btn btn--gold">바로가기 →</a>\s*(?=</div>)','\n',m); st['orphan']+=k
    if 'href="/tools/interview-review"' in m: rel.insert(0,('/tools/interview-review','면접 복기 테스트 (무료)'))
    seen={'/blog/'+slug};L=[]
    for h,t in rel+tools:
        if h in seen or not t: continue
        if h.startswith('/') and not os.path.exists(h.split('?')[0].split('#')[0].lstrip('/')+'.html'): continue
        seen.add(h);L.append((h,t))
    if L:
        li=lambda q:'<ul>'+''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in q)+'</ul>'
        nx='<div class="related-posts"><section class="next"><h2>이어서 볼 글과 도구</h2>'+li(L[:8])+(f'<details><summary>{len(L)-8}개 더 보기</summary>{li(L[8:])}</details>' if len(L)>8 else '')+'</section></div>\n'
        p=m.find('<nav class="post-nav"')
        if p<0:
            p=m.rfind('</div>'); p=m.rfind('</div>',0,p)  # post-body 끝
            q=m.rfind('</div>',0,p); p=p
        m=m[:p]+nx+m[p:]; st['next']+=1
    # 목차 링크
    x=re.search(r'<div style="[^"]*">\s*<div style="[^"]*">\s*📑 목차</div>\s*<ol[^>]*>(.*?)</ol>\s*</div>',m,re.S)
    if x:
        it=re.findall(r'<li[^>]*>(.*?)</li>',x.group(1),re.S); norm=lambda t:re.sub(r'[\W_]+','',re.sub(r'<[^>]+>|^\s*\d+[.)]\s*','',t))
        hs=list(re.finditer(r'<h2([^>]*)>(.*?)</h2>',m,re.S)); ids={}
        for n,t in enumerate(it):
            for hh in hs:
                if hh.start() in ids: continue
                a1,b1=norm(t),norm(re.sub(r'^\s*\d+[.)]\s*','',re.sub(r'<[^>]+>','',hh.group(2))))
                if a1 and (a1==b1 or a1 in b1 or b1 in a1): ids[hh.start()]=n; break
        have=set(ids.values())
        toc='<nav class="toc" aria-label="목차"><b>목차</b><ol>'+''.join(f'<li><a href="#s{n+1}">{t}</a></li>' if n in have else f'<li>{t}</li>' for n,t in enumerate(it))+'</ol></nav>'
        st['toc_ok']+=len(have); st['toc_all']+=len(it)
        for pos in sorted(ids,reverse=True):
            n=ids[pos]
            if 'id=' in re.match(r'<h2[^>]*>',m[pos:]).group(0): continue
            m=m[:pos]+f'<h2 id="s{n+1}"'+m[pos+3:]
        m=m.replace(x.group(0),toc,1); st['toc']+=1
    # 판매 연결
    if cat!='/fortune':
        w=pick(slug,cat,idx)
        m,n1=drop(m,r'<div id="iv-cta"'); m,n2=drop(m,r'<p id="wait-luck"','p')
        y=re.search(r'<div class="saju-inline"',m); pos=y.start() if y else -1
        m,n3=drop(m,r'<div class="saju-inline"'); st['oldcta']+=n1+n2+n3
        m,n4=drop(m,r'<div class="mg-cross"'); st['mg']+=n4
        if w:
            hs=[h.start() for h in re.finditer(r'<h2\b',m) if '이어서 볼 글' not in m[h.start():h.start()+60]]
            pos=hs[2] if len(hs)>3 else (hs[1] if len(hs)>1 else m.find('<div class="related-posts"'))
            m=m[:pos]+w+'\n'+m[pos:]; st['fn']+=1; st['fn:'+re.search(r'data-k="([^"]+)',w).group(1)]+=1
            if slug in JUMP:
                e=cut(m,m.find('<div class="answer-box"')); m=m[:e]+f'\n<p class="fn__jump"><a href="#jb-fn">{JUMP[slug]}</a></p>'+m[e:]; st['jump']+=1
    return s[:a]+m+s[b:]
TW={**{k:lambda:birth('2027년,<br>옮기기 좋은 달은 언제일까요',D_N,NY,'move') for k in 'raise career-length severance handover resignation-checklist resignation-letter employment-certificate salary retirement-income-tax-calculator'.split()},
**{k:lambda:birth('지원서를 몰아 넣을 달,<br>먼저 정해 두세요',D_S,SAJU,'apply') for k in ['unemployment-benefit','dday']},
**{k:lambda:birth('면접이 몰린 시기,<br>내 합격운은 어떨까요',D_S,SAJU,'interview') for k in ['interview-question-picker','timer']},
**{k:DQ17 for k in 'resume-builder star word-count cover-letter-form keyword career-description'.split()}}
TOG="<script>function toggleMenu(){var m=document.getElementById('mobileMenu'),b=document.getElementById('menuBtn');if(!m||!b)return;m.classList.toggle('open');b.textContent=m.classList.contains('open')?'✕ 닫기':'☰ 메뉴';}</script>\n"
def tail(s,x): i=s.rindex('</body>'); return s[:i]+x+s[i:]
idx=0
for f in sorted(files):
    s=rd(f); o=s
    s=re.sub(r'<header class="site-header">.*?</header>',lambda _:HEADER,s,count=1,flags=re.S)
    i=s.find('<div class="mobile-menu" id="mobileMenu">')
    if i>0: s=s[:i]+MOB+s[cut(s,i):]
    s=re.sub(r'<nav class="footer__nav"[^>]*>.*?</nav>',lambda _:FOOT,s,count=1,flags=re.S)
    s=re.sub(r'https://fonts\.googleapis\.com/css2\?family=Noto\+Sans\+KR[^"\']*',FONT,s)
    s=s.replace('/assets/site.4842808e.css',SITE).replace('/assets/blog.bbf5ec26.css',BLOG)
    s=re.sub(r"'Noto Sans KR'(?!,\s*sans-serif;font-size:17)","'IBM Plex Sans KR','Noto Sans KR'",s)
    if f.startswith('blog/'): idx+=1; s=blog(f,s,idx)
    w=None
    if f.startswith('tools/') and f[6:-5] in TW: w=TW[f[6:-5]]()
    elif f=='cover-letter-examples.html': w=DQ17()
    elif f=='daily-question.html': w=birth('면접이 몰린 시기,<br>내 합격운은 어떨까요',D_S,SAJU,'interview')
    elif f in('ncs.html','personality-test.html'): w=birth('시험 준비와 함께,<br>지원할 달도 정해 두세요',D_S,SAJU,'apply')
    if w:
        p=[x.start() for x in re.finditer(r'<h2[^>]*>[^<]*자주 묻는',s)]
        if p: s=s[:p[0]]+w+'\n'+s[p[0]:]; st['toolfn']+=1
        else: st['toolfn_miss']+=1; print('no faq',f)
    if 'class="fn' in s and FJS not in s: s=tail(s,f'<script src="{FJS}" defer></script>\n')
    if 'function toggleMenu' not in s: s=tail(s,TOG)
    s,k=re.subn(r'(<b>)\d+px;[^<>"]*">',r'\1',s); st['leak']+=k
    s=re.sub(r'<svg.*?</svg>',lambda g:re.sub(r'#(fff8e7|e8d9a8|c9a227|c4871a)\b',lambda h:{'fff8e7':'#f1f3ff','e8d9a8':'#c5ccff','c9a227':'#1F3BFF','c4871a':'#1F3BFF'}[h.group(1).lower()],g.group(0),flags=re.I),s,flags=re.S)
    if s!=o: wr(f,s); st['files']+=1
# 생일 이어받기
for f,i in [('tools/job-saju.html','sjBirth'),('tools/new-year-job-luck-2027.html','sjBirth'),('tools/job-fortune.html','jfBirth'),('tools/new-year-fortune-2027.html',None)]:
    if not i: continue
    s=rd(f); js="<script>/* 글에서 넣은 생일 이어받기 */(function(){try{var b=sessionStorage.getItem('jb-birth'),i=document.getElementById('"+i+"');if(b&&i&&!i.value){i.value=b;var go=sessionStorage.getItem('jb-go');document.addEventListener('DOMContentLoaded',function(){i.dispatchEvent(new Event('input',{bubbles:true}));setTimeout(function(){var o=document.getElementById('sjOut')||document.getElementById('jfOut');if(o&&o.innerHTML.trim())window.scrollTo({top:o.getBoundingClientRect().top+scrollY-84,behavior:'smooth'});},250);});}}catch(e){}})();</script>\n"
    assert '</main>' in s; s=s.replace('</main>','</main>\n'+js,1); wr(f,s); st['carry']+=1
json.dump(dict(SITE=SITE,BLOG=BLOG,HOME=HOME,FJS=FJS),open(H+'/assets.json','w'))
print(dict(st))
