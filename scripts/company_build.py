"""기업 채용 페이지 생성기 — company/samsung.html의 머리·꼬리를 그대로 쓰고 본문만 바꾼다.
사실(일정·전형)은 2곳 이상 교차검증된 것만 넣는다. 출처는 각 표 아래에 적는다.
사용: python3 scripts/company_build.py
"""
import json, re, html

UPD = "2026-12-28"
SHELL = open("company/samsung.html", encoding="utf-8").read()

T = 'style="text-align:left;padding:7px 8px;border-bottom:2px solid var(--black)"'
D = 'style="padding:7px 8px;border-bottom:1px solid var(--gray-100);vertical-align:top"'
P = 'style="font-size:.92rem;line-height:1.85;color:var(--text-sub);"'
SRC = 'style="font-size:.78rem;color:var(--text-muted);margin:8px 0 0"'


def table(head, rows):
    h = "".join(f"<th {T}>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td {D}>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div style="overflow-x:auto;margin:12px 0 0"><table style="border-collapse:collapse;font-size:.88rem;min-width:420px;width:100%"><tr>{h}</tr>{b}</table></div>'


def src(links):
    return f'<p {SRC}>출처: ' + ", ".join(f'<a href="{u}" target="_blank" rel="noopener" style="color:inherit;">{n}</a>' for n, u in links) + "</p>"


def section(label, title, inner, sid=""):
    i = f' id="{sid}"' if sid else ""
    return f'<div class="analysis-section"{i}><div class="analysis-section__label">{label}</div><h2 class="analysis-section__title">{title}</h2>{inner}</div>'


def ul(items):
    return f'<ul {P[:-1]}padding-left:18px;">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def build(c):
    s = SHELL
    url = f"https://jobok.co.kr/company/{c['slug']}"
    title = c["title"] + " | 좋은 취업"
    # head
    s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", s, count=1, flags=re.S)
    for k in ['name="description"', 'property="og:description"']:
        s = re.sub(rf'<meta {k} content="[^"]*"', f'<meta {k} content="{c["desc"]}"', s, count=1)
    s = re.sub(r'<meta name="keywords" content="[^"]*"', f'<meta name="keywords" content="{c["keywords"]}"', s, count=1)
    s = s.replace("https://jobok.co.kr/company/samsung", url)
    s = re.sub(r'<meta property="og:title" content="[^"]*"', f'<meta property="og:title" content="{html.escape(title)}"', s, count=1)
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": "https://jobok.co.kr/"},
        {"@type": "ListItem", "position": 2, "name": "기업 채용 분석", "item": "https://jobok.co.kr/jobs"},
        {"@type": "ListItem", "position": 3, "name": c["name"] + " 채용", "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in c["faq"]]}
    scripts = re.findall(r'<script type="application/ld\+json">.*?</script>', s, re.S)
    s = s.replace(scripts[0], '<script type="application/ld+json">' + json.dumps(bc, ensure_ascii=False) + "</script>", 1)
    s = s.replace(scripts[1], '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script>", 1)
    # body
    body = f'''<main>
  <div class="container">
    <nav class="breadcrumb" style="padding-top:calc(var(--header-h) + 16px);">
      <a href="/">홈</a><span>›</span><a href="/jobs">기업 채용</a><span>›</span>{c['name']}
    </nav>
    <div class="company-hero">
      <div class="company-hero__type">{c['type']}</div>
      <h1 class="company-hero__name">{c['h1']}</h1>
      <div class="company-hero__eng">{c['eng']}</div>
      <p class="company-hero__desc">{c['hero']}</p>
      <a href="{c['official']}" target="_blank" rel="noopener" class="btn btn--primary">공식 채용 홈페이지 바로가기 →</a>
    </div>
    <div class="answer-box" style="background:#fff8e7;border:1.5px solid #c9a227;border-radius:12px;padding:16px 18px;margin:24px 0 0"><div style="font-size:.8rem;font-weight:800;color:#a8841a;margin-bottom:6px">{UPD} 업데이트 · 핵심 답변</div><p style="margin:0;font-size:.95rem;line-height:1.8">{c['answer']}</p></div>
'''
    for sec in c["sections"]:
        body += section(*sec) + "\n"
    if c.get("apt", True):
        body += '<div id="apt-cta" style="background:#111;color:#fff;border-radius:14px;padding:20px 22px;margin:28px 0"><div style="font-size:.78rem;font-weight:800;color:#c9a227;margin-bottom:6px">무료 연습</div><div style="font-size:1.05rem;font-weight:800;line-height:1.5;margin-bottom:10px">' + c["name"] + ' 인적성 전에, 대기업 적성 유형 100문항을 무료로 풀어 보세요</div><a href="/aptitude?utm_source=company&utm_campaign=' + c["slug"] + '" onclick="gtag&&gtag(\'event\',\'company_apt_click\',{co:\'' + c["slug"] + '\'});" style="display:inline-block;background:#c9a227;color:#111;font-weight:800;padding:10px 18px;border-radius:10px;text-decoration:none">무료로 풀어보기 →</a></div>\n'
    faqh = "".join(f'<h3 style="font-size:1rem;font-weight:700;margin:16px 0 6px;">Q. {q}</h3><p style="font-size:.9rem;line-height:1.8;color:var(--text-sub);margin:0;">{a}</p>' for q, a in c["faq"])
    body += section("FAQ", "자주 묻는 질문", faqh, c["slug"] + "-faq") + "\n"
    def _t(u, t):
        import os
        f = u.lstrip("/") + ".html"
        if os.path.exists(f):
            m = re.search(r"<title>(.*?)</title>", open(f, encoding="utf-8").read(), re.S)
            if m:
                return html.unescape(m.group(1)).replace(" | 좋은 취업", "").strip()
        return t
    c["related"] = [(_t(u, t), u) for t, u in c["related"]]
    rel = "".join(f'<a href="{u}" class="post-item" style="display:grid;grid-template-columns:1fr;padding:16px 0;border-bottom:1px solid var(--gray-100);"><div><div class="post-item__cat">관련 글</div><div class="post-item__title">{t}</div></div></a>' for t, u in c["related"])
    body += section("관련 글", f"{c['name']} 지원 전에 읽어야 할 글", f'<div class="post-list">{rel}</div>') + '''
    <p style="font-size:.8rem;color:var(--text-muted);margin:28px 0 80px;line-height:1.7">일정·전형은 공고마다 바뀔 수 있습니다. 지원 전 공식 채용 홈페이지의 공고 원문을 확인하세요. 작성: <a href="/about" style="color:inherit;">15년차 인사담당자</a> · 새 공고가 나오면 이 페이지에 반영합니다.</p>
  </div>
</main>'''
    i, j = s.find("<main"), s.find("</main>") + 7
    s = s[:i] + body + s[j:]
    # 꼬리 스크립트: 공고 위젯 제거
    a = s.find("// 원티드 API로 실시간 공고"); b = s.find("document.getElementById('jobCount').textContent = '';")
    if a > 0 and b > a:
        s = s[:a] + s[b + len("document.getElementById('jobCount').textContent = '';"):]
    open(f"company/{c['slug']}.html", "w", encoding="utf-8").write(s)
    return f"company/{c['slug']}.html"


S_HYNIX_NEWS = [
    ("디지털데일리(2026.7.30)", "https://www.ddaily.co.kr/page/view/2026073008421596124"),
    ("경향신문(2026.7.30)", "https://www.khan.co.kr/article/202607300836001"),
]
COS = []

COS.append(dict(
    slug="sk-hynix", name="SK하이닉스", h1="SK하이닉스 채용", eng="SK hynix", type="대기업 · 메모리 반도체",
    title="SK하이닉스 채용 일정 2027 상반기 (2026 실제 일정·SKCT·경험기술서·하프데이 면접)",
    desc="SK하이닉스 2027 상반기 채용 일정은 발표 전입니다. 2026년 상반기(3월)·하반기(8월) 일정과 바뀐 전형(경험기술서·SKCT 분리·반나절 면접)을 정리했습니다.",
    keywords="SK하이닉스 채용, SK하이닉스 채용 일정, SK하이닉스 채용 2027, SKCT 일정, SK하이닉스 경험기술서, SK하이닉스 면접, SK하이닉스 학력 제한 폐지",
    hero="D램·낸드플래시 중심의 메모리 반도체 기업. 2026년 하반기 신입 채용부터 학력 제한을 없애고 전형을 크게 바꿨습니다.",
    official="https://talent.skhynix.com/",
    answer="SK하이닉스 <strong>2027 상반기 신입 채용 일정은 아직 발표 전</strong>입니다. 2026년에는 <strong>상반기 3월 10~23일</strong>, <strong>하반기 8월 20~26일</strong>에 기술사무직 신입 지원서를 받았습니다. 2026 하반기부터는 <strong>자기소개서 대신 경험기술서</strong>를 내고, SKCT를 <strong>심층·인지 두 번</strong> 나눠 보며, 면접은 <strong>반나절 심층면접</strong>으로 바뀌었습니다. 같은 흐름이라면 2027년에도 3월 접수를 기준으로 겨울에 준비를 시작하면 됩니다.",
    sections=[
        ("2026 실제 일정", "SK하이닉스 신입 채용, 2026년엔 언제 했나", table(
            ["구분", "2026 상반기", "2026 하반기"],
            [["지원서 접수", "3월 10일 ~ 23일", "8월 20일 ~ 26일"],
             ["SKCT", "서류 합격자 대상", "심층 9월 → 인지 10월(분리 응시)"],
             ["면접", "SKCT 이후", "반나절(Half-Day) 심층면접"]])
         + src([("자소설닷컴 공고(2026 상반기)", "https://jasoseol.com/recruit/103075"),
                ("잡플래닛(2026.3.18)", "https://www.jobplanet.co.kr/contents/news-8065")] + S_HYNIX_NEWS +
               [("잡플래닛(하반기 전형)", "https://www.jobplanet.co.kr/contents/news-8414"),
                ("링커리어(하반기 경험기술서)", "https://linkareer.com/stem-community/stem-bestofbest/6405544")])
         + f'<p {P}>2027 상반기 공고가 나오면 이 표에 바로 반영합니다. SK하이닉스는 신입 공채 외에 경력·전임직(생산직)은 수시로 공고를 내므로, 공식 채용 홈페이지(Talent Hub)를 함께 확인하세요.</p>', "schedule"),
        ("2026 하반기부터 바뀐 점", "SK하이닉스 전형, 무엇이 달라졌나", table(
            ["항목", "이전", "2026 하반기부터"],
            [["지원 자격", "학력 요건 있음", "학력·연령 제한 없음"],
             ["서류", "문답형 자기소개서", "경험기술서(직무 전문성 · AI 활용 문제 해결 경험)"],
             ["SKCT", "하루에 응시", "심층(인성·가치관)과 인지(언어·수리·추리)를 나눠 응시"],
             ["면접", "20~30분", "과제 + 면접으로 이뤄진 반나절 심층면접"],
             ["특별 트랙", "없음", "AI 해커톤 우수자는 서류 면제, 바로 면접"]])
         + ul(["IT·Solution SW 직무는 SKCT 심층검사 대신 <strong>코딩테스트</strong>를 봅니다.",
               "AI 화상 인터뷰 <strong>A!SK</strong>는 2025년 하반기에 도입된 SK하이닉스 고유 전형입니다.",
               "SKCT 영역별 문제 유형은 <a href=\"/blog/aptitude-test-question-types\" style=\"color:var(--gold);font-weight:700;\">인적성검사 문제 유형 총정리</a>에서 연습할 수 있습니다."])
         + src(S_HYNIX_NEWS + [("SK하이닉스 뉴스룸(학력 제한 폐지)", "https://news.skhynix.co.kr/ai-talent-recruit-2026/"),
                               ("SK하이닉스 뉴스룸(Talent hy-way)", "https://news.skhynix.co.kr/recruit-talent-hy-way/"),
                               ("아이뉴스24", "https://inews24.com/view/1999139"),
                               ("잡플래닛", "https://www.jobplanet.co.kr/contents/news-8414")]), "changes"),
        ("인사담당자 관점", "경험기술서는 면접 질문지가 됩니다", f'''<p {P}>자기소개서가 '나는 어떤 사람인가'를 말하는 글이라면, 경험기술서는 <strong>'무엇을 해 봤고 어떻게 풀었나'를 검증받는 기록</strong>입니다. 평가하는 쪽에서는 반나절 면접에서 이 기록을 펼쳐 놓고 깊게 묻습니다. 그래서 준비 순서가 달라집니다.</p>'''
         + ul(["<strong>경험 1~2개를 깊게</strong>: 목록을 늘어놓기보다 하나를 골라 문제 정의 → 내가 한 일 → 결과(숫자) → 다시 한다면 무엇을 바꿀지까지 씁니다.",
               "<strong>AI 활용은 과정으로</strong>: 'AI를 썼다'보다 어떤 판단을 AI에 맡기고 무엇을 내가 검증했는지가 질문받는 지점입니다.",
               "<strong>말로 설명할 수 있는 것만</strong>: 기술서에 쓴 용어·수치는 면접에서 그대로 되묻습니다. 설명 못 할 표현은 빼는 편이 안전합니다.",
               "작성 요령은 <a href=\"/blog/cover-letter-experience-question\" style=\"color:var(--gold);font-weight:700;\">경험 문항 쓰는 법</a>, 면접 대비는 <a href=\"/blog/interview-final-strategy\" style=\"color:var(--gold);font-weight:700;\">최종면접 전략</a>에 정리했습니다."])),
    ],
    faq=[
        ("SK하이닉스 2027 상반기 채용 일정은?", "아직 발표 전입니다. 2026년에는 상반기 3월 10~23일, 하반기 8월 20~26일에 지원서를 받았습니다. 공고가 나오면 이 페이지에 반영합니다."),
        ("SK하이닉스는 학력 제한이 없나요?", "2026년 하반기 신입 채용부터 학력·연령 제한을 없앴습니다. 대신 경험기술서와 반나절 심층면접으로 직무 역량을 봅니다."),
        ("SK하이닉스 자기소개서는 없어졌나요?", "2026 하반기부터 문답형 자기소개서 대신 직무 전문성과 AI 활용 문제 해결 경험을 쓰는 경험기술서를 냅니다."),
        ("SKCT는 언제 보나요?", "2026 하반기에는 심층검사(9월)와 인지검사(10월)를 나눠 봤습니다. IT·Solution SW 직무는 심층 대신 코딩테스트를 봅니다."),
    ],
    related=[("인적성검사 문제 유형 총정리 (무료 예시 문제)", "/blog/aptitude-test-question-types"),
             ("자소서 경험 문항 쓰는 법", "/blog/cover-letter-experience-question"),
             ("최종면접 전략", "/blog/interview-final-strategy"),
             ("서류 결과 언제 나올까? 발표 기간·연락 시간", "/blog/document-result-notification")],
))

S_KIA = [
    ("현대자동차그룹 뉴스룸(2026.9.8)", "https://www.hyundaimotorgroup.com/ko/news/kia-2026-recruitment"),
    ("한국경제(2026.9.8)", "https://www.hankyung.com/article/202609080124P"),
    ("잡플래닛(2026.9.15)", "https://www.jobplanet.co.kr/contents/news-8461"),
    ("링커리어", "https://linkareer.com/stem-community/stem-employment/6512504"),
]
COS.append(dict(
    slug="kia", name="기아", h1="기아 채용", eng="Kia", type="대기업 · 자동차",
    title="기아 채용 일정 2027 상반기 (2026 실제 일정·역량검사·AI 문제해결력 전형)",
    desc="기아 2027 상반기 채용 일정은 발표 전입니다. 2026년 상반기(4월)·하반기(9월) 실제 접수 일정, 전형 순서, 새로 생긴 AI 문제해결력 평가를 정리했습니다.",
    keywords="기아 채용, 기아 채용 일정, 기아 채용 2027, 기아 신입 채용, 기아 역량검사, 기아 면접, 기아 탤런트 라운지",
    hero="현대자동차그룹의 완성차 기업. 대졸 신입은 직군별 공채로, 생산직은 '엔지니어' 공고로 따로 뽑습니다.",
    official="https://career.kia.com/",
    answer="기아 <strong>2027 상반기 신입 채용 일정은 아직 발표 전</strong>입니다. 2026년에는 <strong>상반기 4월 1~13일</strong>(41개 부문), <strong>하반기 9월 15~29일</strong>(30개 부문)에 지원서를 받았고, 두 번 모두 <strong>마감이 오전 11시</strong>였습니다. 전형은 지원서 → 역량검사·서류 → 1차 면접 → 2차 면접 → 채용검진 순서이며, 2026 하반기에는 <strong>AI 문제해결력 평가</strong>가 새로 들어갔습니다. 지원은 기아 탤런트 라운지(career.kia.com)에서 합니다.",
    sections=[
        ("2026 실제 일정", "기아 신입 채용, 2026년엔 언제 했나", table(
            ["구분", "2026 상반기", "2026 하반기"],
            [["지원서 접수", "4월 1일 11시 ~ 13일 11시", "9월 15일 11시 ~ 29일 11시"],
             ["모집 부문", "생산/제조·IT·사업/기획·경영지원·연구개발 41개 부문", "30개 부문(신입·경력 동시 모집)"],
             ["새로 생긴 것", "-", "AI 문제해결력 검증 단계"]])
         + src([("서울대 컴퓨터공학부 공지(2026.4.10)", "https://cse.snu.ac.kr/en/community/notice/25006"),
                ("삼육대 취업지원팀 공지(2026.4.9)", "https://www.syu.ac.kr/dmzw")] + S_KIA)
         + f'<p {P}>같은 기간에 <strong>전환형 인턴</strong>(2026 상반기: 4월 8~20일 접수, 4학년 1학기 재학생 대상)도 따로 뽑았습니다. 생산직은 별도의 엔지니어 공고로 연중 나옵니다.</p>', "schedule"),
        ("전형 순서", "기아 채용 전형은 이렇게 진행됩니다", table(
            ["단계", "내용"],
            [["① 지원서 접수", "기아 탤런트 라운지(career.kia.com) 온라인 접수"],
             ["② 역량검사 · 서류전형", "역량검사와 서류를 함께 봅니다"],
             ["③ 1차 면접", ""],
             ["④ 2차 면접", ""],
             ["⑤ 채용검진 → 최종 합격", ""]])
         + src([("삼육대 취업지원팀 공지(2026.4.9)", "https://www.syu.ac.kr/dmzw"),
                ("링커리어(2026 상반기 정리)", "https://linkareer.com/stem-community/stem-employment/6371376")])
         + ul(["AI 역량검사 형식이 낯설다면 <a href=\"/blog/ai-competency-test\" style=\"color:var(--gold);font-weight:700;\">AI 역량검사 준비법</a>을 먼저 보세요.",
               "2026 하반기 공고에는 일부 IT 직무에 코딩테스트가 있다고 안내됐습니다(잡플래닛 공고 정리 기준). 해당 여부는 공고 원문에서 확인하세요."]), "process"),
        ("인사담당자 관점", "AI 문제해결력 평가, 무엇을 보려는 걸까", f'''<p {P}>기아는 2026 하반기에 <strong>AI를 문제 해결의 파트너로 쓰는 '인간-AI 협업형 인재'</strong>를 뽑겠다며 AI 문제해결력 검증 단계를 넣었습니다(현대자동차그룹 뉴스룸). 평가하는 쪽 입장에서 이런 단계는 '정답'보다 <strong>과정</strong>을 보려는 장치입니다.</p>'''
         + ul(["<strong>질문을 잘 쪼개는가</strong>: 큰 과제를 AI에게 그대로 던지기보다 단계로 나눠 묻는 능력.",
               "<strong>결과를 검증하는가</strong>: AI가 낸 답의 오류·근거를 확인하고 고치는 과정.",
               "<strong>최종 판단은 내가</strong>: 어떤 결론을 왜 골랐는지 말로 설명할 수 있어야 합니다.",
               "평소에 AI로 과제를 할 때 '무엇을 묻고, 무엇을 고쳤는지' 기록해 두면 자소서·면접 소재가 됩니다. 관련 글: <a href=\"/blog/cover-letter-ai-experience\" style=\"color:var(--gold);font-weight:700;\">자소서 AI 활용법</a>."])),
    ],
    faq=[
        ("기아 2027 상반기 채용 일정은?", "아직 발표 전입니다. 2026년에는 상반기 4월 1~13일, 하반기 9월 15~29일에 지원서를 받았습니다. 공고가 나오면 이 페이지에 반영합니다."),
        ("기아 채용 마감 시간은?", "2026년 상반기·하반기 모두 마감 시각이 오전 11시였습니다. 오후로 착각하기 쉬우니 공고에서 마감 시각을 꼭 확인하세요."),
        ("기아 채용 전형 순서는?", "지원서 접수 → 역량검사·서류전형 → 1차 면접 → 2차 면접 → 채용검진 → 최종 합격 순서입니다."),
        ("기아 채용은 어디서 지원하나요?", "기아 탤런트 라운지(career.kia.com)에서 온라인으로 지원합니다."),
    ],
    related=[("AI 역량검사 준비법 (게임·인성검사·영상면접)", "/blog/ai-competency-test"),
             ("자소서 AI 활용법 (어디까지 써도 되나)", "/blog/cover-letter-ai-experience"),
             ("현대자동차 채용 일정과 전형", "/company/hyundai"),
             ("최종면접 전략", "/blog/interview-final-strategy")],
))

COS.append(dict(
    slug="hyundai", name="현대자동차", h1="현대자동차 채용", eng="Hyundai Motor Company", type="대기업 · 자동차·모빌리티",
    title="현대자동차 채용 일정 2027 (2026 하반기 실제 일정·HMAT·전형 순서)",
    desc="현대자동차 2027 신입 채용 일정은 발표 전입니다. 2026 하반기(9월 1~14일) 실제 일정, 서류부터 종합면접까지 전형 순서, HMAT 준비 포인트를 정리했습니다.",
    keywords="현대자동차 채용, 현대자동차 채용 일정, 현대차 채용 2027, 현대자동차 신입 채용, HMAT, 현대자동차 인적성, 현대자동차 면접",
    hero="현대자동차그룹의 완성차 기업. 신입은 공고별로 부문을 나눠 뽑고, 그룹 공통 인적성검사(HMAT)를 봅니다.",
    official="https://talent.hyundai.com/",
    answer="현대자동차 <strong>2027 신입 채용 일정은 아직 발표 전</strong>입니다. 2026 하반기에는 <strong>9월 1일 9시 ~ 9월 14일 17시</strong>에 연구개발·디자인·생산/제조·사업/기획·경영지원·IT 부문 신입을 뽑았습니다. 전형은 <strong>서류 → 인적성검사(HMAT) → 직무면접 → 종합면접 → 채용검진</strong> 순서입니다. 다만 공고마다 자격과 절차가 다를 수 있어, 지원은 채용 홈페이지(talent.hyundai.com)의 공고 원문을 기준으로 하세요.",
    sections=[
        ("2026 실제 일정", "현대자동차 2026 하반기 신입 채용", table(
            ["항목", "내용"],
            [["모집 기간", "2026년 9월 1일(화) 9시 ~ 9월 14일(월) 17시"],
             ["접수 방법", "현대자동차 채용 홈페이지 온라인 지원"],
             ["모집 부문", "연구개발 · 디자인 · 생산/제조 · 사업/기획 · 경영지원 · IT"],
             ["채용 설명회", "9월 2일 유튜브 라이브(Team Hyundai Talk)"]])
         + src([("서울대 컴퓨터공학부 공지(2026.8.26)", "https://cse.snu.ac.kr/en/community/notice/25442"),
                ("고려대 경영대 취업지원센터", "https://biz.korea.ac.kr/cdc/recruitment/recruitment_view?no=14551"),
                ("잡플래닛(2026.9.1)", "https://www.jobplanet.co.kr/contents/news-8431"),
                ("링커리어", "https://linkareer.com/stem-community/stem-employment/6467009")])
         + f'<p {P}>현대자동차는 상·하반기 한 번씩만 뽑는 방식이 아니라 공고 단위로 신입을 모집합니다. 2027년 공고가 나오면 이 페이지에 반영합니다. 생산직(모빌리티 기술인력) 채용은 <a href="/blog/hyundai-motor-production-guide" style="color:var(--gold);font-weight:700;">현대자동차 생산직 채용 가이드</a>에 따로 정리했습니다.</p>', "schedule"),
        ("전형 순서", "현대자동차 채용 전형은 이렇게 진행됩니다", table(
            ["단계", "내용"],
            [["① 서류전형", "지원서·자기소개서"],
             ["② 인적성검사(HMAT)", "인성검사 + 적성검사. 적성 포함 여부는 공고·직무마다 다릅니다"],
             ["③ 직무면접", "지원 직무 관련 역량·경험 검증"],
             ["④ 종합면접", "조직 적합성·인성 평가"],
             ["⑤ 채용검진 → 최종 합격 및 입사", ""]])
         + src([("고려대 경영대 취업지원센터(2026 하반기 공고)", "https://biz.korea.ac.kr/cdc/recruitment/recruitment_view?no=14551"),
                ("링커리어 공고(경영지원 부문)", "https://linkareer.com/activity/346965"),
                ("잡플래닛(HMAT 정리, 2026.10.2)", "https://www.jobplanet.co.kr/contents/news-8494")])
         + ul(["HMAT는 문항 수와 시간을 공식으로 공개하지 않습니다. 적성검사가 있다고 가정하고 준비하는 편이 안전합니다.",
               "적성 유형 연습은 <a href=\"/blog/aptitude-test-question-types\" style=\"color:var(--gold);font-weight:700;\">인적성검사 문제 유형 총정리</a>, 무료로 풀어 볼 수 있는 <a href=\"/aptitude\" style=\"color:var(--gold);font-weight:700;\">인적성 연습 문제</a>도 있습니다."]), "process"),
        ("인사담당자 관점", "직무면접과 종합면접은 보는 것이 다릅니다", f'''<p {P}>면접이 두 번이라는 건 <strong>평가 질문이 겹치지 않는다</strong>는 뜻입니다. 같은 답을 두 번 준비하면 두 번째 면접에서 할 말이 없어집니다.</p>'''
         + ul(["<strong>직무면접</strong>: 실무진이 '바로 같이 일할 수 있나'를 봅니다. 자소서에 쓴 경험의 역할·수치·판단 근거를 끝까지 파고듭니다.",
               "<strong>종합면접</strong>: '이 조직에서 오래 성장할 사람인가'를 봅니다. 지원 동기, 갈등 상황, 실패 경험처럼 태도를 보는 질문이 늘어납니다.",
               "<strong>자소서와 면접의 연결</strong>: 서류에 쓴 문장은 면접 질문의 출발점입니다. 제출한 지원서를 면접 전에 다시 읽고, 각 문장마다 '왜?'에 답할 수 있게 준비하세요.",
               "더 자세한 대비는 <a href=\"/blog/interview-final-strategy\" style=\"color:var(--gold);font-weight:700;\">최종면접 전략</a>, <a href=\"/blog/interview-common-questions\" style=\"color:var(--gold);font-weight:700;\">면접 자주 나오는 질문 50개</a>를 보세요."])),
    ],
    faq=[
        ("현대자동차 2027 채용 일정은?", "아직 발표 전입니다. 2026 하반기에는 9월 1일 9시부터 9월 14일 17시까지 신입 지원서를 받았습니다. 공고가 나오면 이 페이지에 반영합니다."),
        ("현대자동차 채용 전형 순서는?", "서류전형 → 인적성검사(HMAT) → 직무면접 → 종합면접 → 채용검진 → 최종 합격 순서입니다. 공고마다 절차가 다를 수 있습니다."),
        ("현대자동차 HMAT에 적성검사가 있나요?", "공고·직무마다 다릅니다. 적성 없이 인성검사만 본 사례도 있어, 적성검사가 있다고 가정하고 준비하는 편이 안전합니다."),
        ("현대자동차 채용은 어디서 지원하나요?", "현대자동차 채용 홈페이지(talent.hyundai.com)에서 온라인으로 지원합니다."),
    ],
    related=[("현대자동차 생산직 채용 가이드", "/blog/hyundai-motor-production-guide"),
             ("기아 채용 일정과 전형", "/company/kia"),
             ("인적성검사 문제 유형 총정리", "/blog/aptitude-test-question-types"),
             ("면접 자주 나오는 질문 50개", "/blog/interview-common-questions")],
))

if __name__ == "__main__":
    for c in COS:
        print(build(c))
