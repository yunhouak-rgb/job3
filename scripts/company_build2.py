"""기업 채용 페이지 2차 (롯데·CJ·포스코·LG전자·카카오·토스). 생성 규칙은 company_build.py와 같다."""
from company_build import build, table, src, ul, P

G = 'style="color:var(--gold);font-weight:700;"'
KU = "고려대 경영대 취업지원센터"
COS = []

COS.append(dict(
    slug="lotte", name="롯데", h1="롯데그룹 채용", eng="LOTTE", type="대기업 · 유통·화학·식품",
    title="롯데 채용 일정 2027 (3·6·9·12월 예측가능한 채용·L-TAB·전형)",
    desc="롯데그룹은 3·6·9·12월에 채용 공고를 엽니다. 다음 공고는 2027년 3월 예정. 2026년 실제 일정, L-TAB, 전형 순서를 정리했습니다.",
    keywords="롯데 채용, 롯데그룹 채용, 롯데 채용 일정, 롯데 채용 2027, 3·6·9·12 채용, L-TAB, 롯데 인적성, 롯데 I'M 전형",
    hero="유통·화학·식품·호텔 등 여러 계열사를 둔 그룹. 2024년부터 3·6·9·12월에 그룹 채용 공고를 여는 '예측가능한 채용'을 운영합니다.",
    official="https://recruit.lotte.co.kr/",
    answer="롯데그룹은 <strong>매년 3·6·9·12월에 채용 공고</strong>를 여는 '예측가능한 채용'을 운영합니다. 2026년에는 <strong>3월 4일 · 6월 2일 · 9월 1일 · 12월 1일</strong>에 공고가 열렸고, 12월 공고는 12월 18일에 마감됐습니다. 그래서 <strong>다음 공고는 2027년 3월</strong>이 기준입니다. 서류 마감일은 계열사마다 다르고, 서류 합격자는 인적성검사 <strong>L-TAB</strong>을 봅니다. 지원은 롯데 채용 홈페이지(recruit.lotte.co.kr)에서 합니다.",
    sections=[
        ("2026 실제 일정", "롯데 채용, 2026년엔 언제 열렸나", table(
            ["공고", "열린 날", "비고"],
            [["3월 공고", "3월 4일~", "서류 마감은 계열사별로 다름"],
             ["6월 공고", "6월 2일~", "6월 23일까지(그룹 공고 기준)"],
             ["9월 공고", "9월 1일~", "9월 21일까지(그룹 공고 기준)"],
             ["12월 공고", "12월 1일~", "12월 18일까지(그룹 공고 기준)"]])
         + src([(KU + " 3월", "https://biz.korea.ac.kr/cdc/recruitment/recruitment_view?no=14038"),
                (KU + " 6월", "https://biz.korea.ac.kr/cdc/recruitment/recruitment_view?no=14190"),
                (KU + " 9월", "https://biz.korea.ac.kr/cdc/eng/recruitment/recruitment_view?no=14580"),
                (KU + " 12월", "https://biz.korea.ac.kr/cdc/recruitment/recruitment_view.html?no=14958&page=1"),
                ("서울대 컴퓨터공학부 공지(3월)", "https://cse.snu.ac.kr/ko/community/notice/24795"),
                ("자소설닷컴(3월 공고)", "https://jasoseol.com/recruit/102762")])
         + f'<p {P}>모집 전형은 공고마다 인턴 전형, 일반 전형, 스펙 대신 역량·포트폴리오를 보는 <strong>I\'M 전형</strong> 등으로 나뉩니다. 6월과 12월에는 채용 행사 \'롯데 잡카페\'가 열립니다.</p>'
         + src([("퓨처조선(잡카페)", "https://futurechosun.com/archives/150105"), ("서울대 공지(I'M 전형)", "https://cse.snu.ac.kr/en/community/notice/23129")]), "schedule"),
        ("전형", "롯데 전형과 L-TAB", table(
            ["단계", "내용"],
            [["서류전형", "계열사별 지원서"],
             ["L-TAB", "조직적합진단(인성) + 직무적합진단(적성). 온라인"],
             ["면접", "계열사별 진행(예: 하루에 역량·PT·임원면접을 몰아서 보는 ONE DAY 면접)"],
             ["건강검진 → 최종 합격", ""]])
         + src([("링커리어(롯데호텔 2026년 9월 공고)", "https://linkareer.com/activity/347016"),
                ("링커리어(L-TAB 정리)", "https://community.linkareer.com/community/6517731")])
         + ul(["L-TAB 직무적합진단은 언어적 사고·수리적 사고·문제해결을 봅니다(롯데호텔 2026년 9월 공고 기준).",
               "이메일·메신저로 자료가 오는 업무 상황형 문제가 나온다는 후기가 많습니다. 일반 인적성과 형식이 다르니 <a href=\"/blog/aptitude-test-guide\" " + G + ">대기업 인적성 준비법</a>으로 유형을 먼저 익혀 두세요."]), "process"),
        ("인사담당자 관점", "공고가 자주 열리면 준비 방식이 달라집니다", f'<p {P}>1년에 네 번 공고가 열린다는 건 <strong>"이번에 못 내면 1년 기다린다"가 아니라는 뜻</strong>입니다. 대신 계열사·직무별로 뽑는 인원이 적어 직무 적합도가 더 중요해집니다.</p>'
         + ul(["<strong>계열사보다 직무를 먼저</strong>: 같은 영업·MD라도 계열사마다 하는 일이 다릅니다. 지원할 직무를 정하고, 그 직무를 뽑는 계열사를 고르세요.",
               "<strong>자소서는 직무 버전으로 관리</strong>: 분기마다 지원할 수 있으니 직무별 기본 자소서를 만들어 두고 계열사에 맞게 다듬는 편이 효율적입니다.",
               "<strong>떨어지면 다음 분기에 보완</strong>: 3개월 뒤 다시 기회가 오니 탈락 이유를 정리해 두세요. 관련 글: <a href=\"/blog/reapply-after-rejection\" " + G + ">불합격 후 재지원 전략</a>."])),
    ],
    faq=[("롯데 다음 채용은 언제인가요?", "롯데그룹은 3·6·9·12월에 공고를 엽니다. 2026년 12월 공고가 12월 18일에 마감됐으므로 다음은 2027년 3월이 기준입니다."),
         ("롯데 L-TAB은 무엇인가요?", "롯데 인적성검사로 조직적합진단(인성)과 직무적합진단(적성) 두 단계입니다. 서류 합격자에게 온라인으로 안내됩니다."),
         ("롯데 채용은 어디서 지원하나요?", "롯데 채용 홈페이지(recruit.lotte.co.kr)에서 계열사별 공고를 골라 지원합니다.")],
    related=[("대기업 인적성 준비법", "/blog/aptitude-test-guide"), ("불합격 후 재지원 전략", "/blog/reapply-after-rejection"),
             ("서류 결과 언제 나올까?", "/blog/document-result-notification"), ("최종면접 전략", "/blog/interview-final-strategy")],
))

COS.append(dict(
    slug="cj", name="CJ", h1="CJ그룹 채용", eng="CJ Group", type="대기업 · 식품·엔터·물류",
    title="CJ 채용 일정 2027 상반기 (2026 상·하반기 실제 일정·테스트 전형)",
    desc="CJ 2027 상반기 채용 일정은 발표 전입니다. 2026년 상반기(3월 18일~4월 1일)·하반기(9월 16~30일) 실제 일정과 전형 순서를 정리했습니다.",
    keywords="CJ 채용, CJ그룹 채용, CJ 채용 일정, CJ 채용 2027, CJ 신입 공채, CJ 테스트 전형, CJ 하고잡이",
    hero="식품(CJ제일제당)·엔터테인먼트(CJ ENM)·물류(CJ대한통운)·유통(CJ올리브영) 등 계열사를 둔 그룹. 상·하반기 그룹 공채를 유지하고 있습니다.",
    official="https://recruit.cj.net/",
    answer="CJ <strong>2027 상반기 신입 공채 일정은 아직 발표 전</strong>입니다. 2026년에는 <strong>상반기 3월 18일 ~ 4월 1일 17시</strong>, <strong>하반기 9월 16일 ~ 30일 17시</strong>에 지원서를 받았습니다. 전형은 <strong>서류 → 테스트 → 계열사별 맞춤 전형</strong> 순서이고, 상반기 합격자는 7월에 입문 교육을 받았습니다. 지원은 CJ그룹 채용 홈페이지(recruit.cj.net)에서만 받습니다.",
    sections=[
        ("2026 실제 일정", "CJ 신입 공채, 2026년엔 언제 했나", table(
            ["구분", "2026 상반기", "2026 하반기"],
            [["지원서 접수", "3월 18일 ~ 4월 1일 17시", "9월 16일 ~ 30일 17시"],
             ["전형", "서류 → 테스트 → 계열사별 맞춤 전형", "서류 → 테스트 → 계열사별 맞춤 전형"],
             ["입문 교육", "7월", "-"]])
         + src([("CJ뉴스룸(상반기 공채)", "https://cjnews.cj.net/cj%EA%B7%B8%EB%A3%B9-2026%EB%85%84-%EC%83%81%EB%B0%98%EA%B8%B0-%EC%8B%A0%EC%9E%85%EC%82%AC%EC%9B%90-%EA%B3%B5%EA%B0%9C-%EC%B1%84%EC%9A%A9-%EC%8B%9C%EC%9E%91/"),
                ("세계일보(2026.3.18)", "https://www.segye.com/newsView/20260318507267"),
                ("서울대 컴퓨터공학부 공지(하반기 CJ제일제당)", "https://cse.snu.ac.kr/en/community/notice/25625"),
                (KU + "(하반기 CJ제일제당)", "https://biz.korea.ac.kr/cdc/eng/recruitment/recruitment_view?no=14688"),
                ("잡플래닛(2026.9.21)", "https://www.jobplanet.co.kr/contents/news-8474")])
         + f'<p {P}>2026 상반기 공채에는 CJ제일제당, CJ ENM(엔터테인먼트부문), CJ대한통운, CJ올리브영, CJ올리브네트웍스가 참여했습니다(CJ뉴스룸). 계열사별 공고가 따로 열리니 지원할 회사를 먼저 정하세요.</p>', "schedule"),
        ("인사담당자 관점", "'하고잡이'는 결과로 증명한 경험을 묻습니다", f'<p {P}>CJ는 인재상 \'하고잡이\'를 <strong>선언에 그치지 않고 결과로 증명해내는 사람</strong>으로 설명합니다(CJ뉴스룸 FAQ). 자소서와 면접에서 평가하는 쪽이 찾는 건 열정 표현이 아니라 결과입니다.</p>'
         + ul(["<strong>결과 숫자를 앞에</strong>: '열심히 했다'보다 무엇이 얼마나 달라졌는지를 첫 문장에 쓰세요.",
               "<strong>계열사 사업을 구체적으로</strong>: 식품·엔터·물류·유통은 일하는 방식이 완전히 다릅니다. 지원 계열사의 최근 사업 한 가지를 내 경험과 연결하세요.",
               "<strong>테스트 전형 대비</strong>: 인성·인지능력 검사 유형은 <a href=\"/blog/aptitude-test-question-types\" " + G + ">인적성검사 문제 유형 총정리</a>로 미리 연습해 두세요."])),
    ],
    faq=[("CJ 2027 상반기 채용 일정은?", "아직 발표 전입니다. 2026년에는 상반기 3월 18일~4월 1일, 하반기 9월 16~30일에 지원서를 받았습니다."),
         ("CJ 채용 전형 순서는?", "서류 전형 → 테스트 전형 → 계열사별 맞춤 전형 순서입니다."),
         ("CJ 채용은 어디서 지원하나요?", "CJ그룹 채용 홈페이지(recruit.cj.net)에서 온라인으로만 접수합니다.")],
    related=[("인적성검사 문제 유형 총정리", "/blog/aptitude-test-question-types"), ("자소서 경험 문항 쓰는 법", "/blog/cover-letter-experience-question"),
             ("서류 결과 언제 나올까?", "/blog/document-result-notification"), ("최종면접 전략", "/blog/interview-final-strategy")],
))

COS.append(dict(
    slug="posco", name="포스코", h1="포스코 채용", eng="POSCO", type="대기업 · 철강·소재",
    title="포스코 채용 일정 2027 (2026 하반기 실제 일정·PAT·1차 2차 면접)",
    desc="포스코 2027 채용 일정은 발표 전입니다. 2026 하반기(9월 1~16일 접수, 10월 10일 PAT) 실제 일정과 면접 전형을 정리했습니다.",
    keywords="포스코 채용, 포스코 채용 일정, 포스코 채용 2027, 포스코 PAT, 포스코 인적성, 포스코 면접, 포스코그룹 채용",
    hero="포스코그룹의 철강 회사. 대졸 신입은 포스코그룹 6개사가 함께 여는 공채로 뽑습니다.",
    official="https://recruit.posco.com/",
    answer="포스코 <strong>2027 대졸 신입 채용 일정은 아직 발표 전</strong>입니다. 2026 하반기에는 <strong>9월 1일 10시 ~ 9월 16일 15시</strong>에 지원서를 받고, <strong>10월 10일(토) 온라인 PAT</strong>(인적성검사)를 거쳐 1차 면접(직무역량평가) → 2차 면접(가치정합성평가) 순으로 진행했습니다. 입사는 2027년 1월 예정이었고, 모든 입사자를 신원조사합니다. 지원은 포스코 채용 홈페이지(recruit.posco.com)에서 합니다.",
    sections=[
        ("2026 실제 일정", "포스코 2026 하반기 대졸 신입 채용", table(
            ["단계", "일정 · 내용"],
            [["지원서 접수", "9월 1일 10시 ~ 9월 16일 15시"],
             ["PAT(인적성검사)", "10월 10일(토) · 온라인"],
             ["1차 면접", "직무역량평가"],
             ["2차 면접", "가치정합성평가"],
             ["최종 합격", "신원조사 포함 → 2027년 1월 입사 예정"]])
         + src([("포스코 뉴스룸(2026.9.3)", "https://newsroom.posco.com/kr/?p=133025"),
                ("잡플래닛(2026.9.2)", "https://www.jobplanet.co.kr/contents/news-8436"),
                ("링커리어 공고", "https://linkareer.com/activity/347058"),
                (KU, "https://biz.korea.ac.kr/cdc/eng/recruitment/recruitment_view?no=14619"),
                ("링커리어(PAT 정리)", "https://community.linkareer.com/community/6573136")])
         + f'<p {P}>2026 하반기에는 포스코홀딩스·포스코·포스코인터내셔널·포스코이앤씨·포스코DX·RIST 등 6개 그룹사가 같은 기간에 뽑았고, 포스코는 <strong>AI 엔지니어 직무를 새로 만들었습니다</strong>.</p>'
         + src([("서울대 컴퓨터공학부 공지", "https://cse.snu.ac.kr/en/community/notice/25534"), ("경북매일(2026.9.3)", "https://kbmaeil.com/article/20260903500616")]), "schedule"),
        ("인사담당자 관점", "1차는 '일할 수 있나', 2차는 '함께 갈 수 있나'", f'<p {P}>면접 이름 그대로 1차는 직무 역량, 2차는 가치관을 봅니다. 포스코는 근무지가 대부분 포항·광양이라는 점도 면접에서 자주 확인하는 부분입니다(잡플래닛 면접 후기 정리).</p>'
         + ul(["<strong>1차 직무역량평가</strong>: 지원서의 학내외활동·상세활동이 질문의 출발점입니다. 내가 한 역할과 결과를 숫자로 말할 수 있게 정리하세요.",
               "<strong>2차 가치정합성평가</strong>: 회사 가치와 내 판단 기준이 맞는지를 봅니다. 원칙과 이익이 부딪친 경험 하나를 준비해 두면 좋습니다.",
               "<strong>근무지 질문</strong>: 지방 근무에 대한 생각을 막연한 '괜찮다'보다 생활 계획으로 답하세요.",
               "인적성 연습: <a href=\"/blog/aptitude-test-question-types\" " + G + ">인적성검사 문제 유형 총정리</a>."])),
    ],
    faq=[("포스코 2027 채용 일정은?", "아직 발표 전입니다. 2026 하반기에는 9월 1~16일 접수, 10월 10일 온라인 PAT, 이후 1·2차 면접 순으로 진행했습니다."),
         ("포스코 PAT는 언제 보나요?", "2026 하반기에는 10월 10일(토)에 온라인으로 봤습니다. 서류 접수 마감 후 약 3주 뒤입니다."),
         ("포스코 면접은 몇 번인가요?", "두 번입니다. 1차 면접은 직무역량평가, 2차 면접은 가치정합성평가입니다.")],
    related=[("인적성검사 문제 유형 총정리", "/blog/aptitude-test-question-types"), ("최종면접 전략", "/blog/interview-final-strategy"),
             ("면접 자주 나오는 질문 50개", "/blog/interview-common-questions"), ("서류 결과 언제 나올까?", "/blog/document-result-notification")],
))

COS.append(dict(
    slug="lg", name="LG전자", h1="LG전자 채용", eng="LG Electronics", type="대기업 · 전자·가전",
    title="LG전자 채용 일정 2027 (2026 하반기 실제 일정·LG Way Fit Test·자소서 2문항)",
    desc="LG전자 2027 채용 일정은 발표 전입니다. 2026 하반기(8월 24일~9월 13일) 실제 일정, 인적성·AI면접, 자소서 2문항을 정리했습니다.",
    keywords="LG전자 채용, LG전자 채용 일정, LG전자 채용 2027, LG Way Fit Test, LG전자 자소서, LG전자 면접, LG 인적성",
    hero="가전·TV·전장·B2B 솔루션 기업. 신입 채용은 LG전자 채용 홈페이지에서 사업본부·직무별로 진행합니다.",
    official="https://lge-recruit.com/",
    answer="LG전자 <strong>2027 신입 채용 일정은 아직 발표 전</strong>입니다. 2026 하반기에는 <strong>8월 24일 15시 ~ 9월 13일 23시</strong>에 지원서를 받았고, 서류 → 인적성검사(<strong>LG Way Fit Test</strong>)·AI면접 → 1차 면접 → 2차 종합 면접 → 채용검진 순으로 진행했습니다. 자소서는 <strong>2문항</strong>이었고, 그중 하나는 데이터·AI 같은 디지털 도구로 문제를 해결한 경험을 묻습니다. 공인 영어회화 성적(토익스피킹·OPIc) 제출이 필수였습니다.",
    sections=[
        ("2026 실제 일정", "LG전자 2026 하반기 신입 채용", table(
            ["단계", "시기"],
            [["서류 접수", "8월 24일 15시 ~ 9월 13일 23시"],
             ["인적성(LG Way Fit Test) · AI면접", "서류 이후(종합 서류전형)"],
             ["1차 면접 → 2차 종합 면접", "10~11월"],
             ["채용검진 → 최종", "11~12월"]])
         + src([("잡플래닛(2026.8.26)", "https://www.jobplanet.co.kr/contents/news-8418"),
                ("잡플래닛(면접 정리)", "https://www.jobplanet.co.kr/contents/news-8499"),
                ("사람인 공고", "https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=54831272"),
                ("링커리어(자소서 문항)", "https://community.linkareer.com/community/6426725"),
                (KU, "https://biz.korea.ac.kr/cdc/eng/recruitment/recruitment_view?no=14539")]), "schedule"),
        ("자소서", "LG전자 자소서 2문항, 무엇을 묻나", table(
            ["문항", "내용"],
            [["1번", "직무 경험·강점을 바탕으로 한 LG전자 지원 동기"],
             ["2번", "데이터·AI 등 디지털 도구로 문제를 해결·개선하거나 새 방법을 제안해 더 나은 결과를 만든 경험"]])
         + src([("링커리어(2026 하반기 문항)", "https://community.linkareer.com/community/6426725"), ("사람인 공고(총 2문항)", "https://www.saramin.co.kr/zf_user/jobs/view?rec_idx=54831546")])
         + ul(["2번은 <strong>도구 이름보다 문제 정의 → 도구를 고른 이유 → 개선 결과(숫자)</strong> 순서로 쓰는 게 핵심입니다. 면접에서 이 경험을 우리 직무에 어떻게 쓸지 다시 묻습니다.",
               "AI 활용 경험을 쓰는 요령은 <a href=\"/blog/cover-letter-ai-experience\" " + G + ">자소서 AI 활용법</a>에 정리했습니다."]), "essay"),
        ("인사담당자 관점", "LG Way는 면접 답의 방향을 정해 줍니다", f'<p {P}>LG Way는 \'고객을 위한 가치창조\'·\'인간존중의 경영\'을 경영이념으로, \'정도경영\'을 행동방식으로 삼습니다. 면접에서 직접 묻는 경우는 드물어도, 인성 질문에 답할 경험을 고를 때 기준이 됩니다(잡플래닛 면접 정리).</p>'
         + ul(["<strong>고객 가치</strong>: 사용자 불편을 발견하고 바꾼 경험.", "<strong>인간존중</strong>: 갈등 속에서 상대를 존중하며 결과를 만든 경험.",
               "<strong>정도경영</strong>: 원칙을 지키느라 손해를 감수한 경험.", "면접 전체 대비: <a href=\"/blog/interview-final-strategy\" " + G + ">최종면접 전략</a>."])),
    ],
    faq=[("LG전자 2027 채용 일정은?", "아직 발표 전입니다. 2026 하반기에는 8월 24일~9월 13일에 지원서를 받았습니다."),
         ("LG전자 자소서는 몇 문항인가요?", "2026 하반기 기준 2문항입니다. 지원 동기, 그리고 디지털 도구로 문제를 해결한 경험을 묻습니다."),
         ("LG전자 인적성은 무엇을 보나요?", "LG Way Fit Test를 보며, 2026 하반기에는 AI면접과 함께 종합 서류전형 단계에서 진행됐습니다.")],
    related=[("자소서 AI 활용법", "/blog/cover-letter-ai-experience"), ("대기업 인적성 준비법", "/blog/aptitude-test-guide"),
             ("최종면접 전략", "/blog/interview-final-strategy"), ("면접 자주 나오는 질문 50개", "/blog/interview-common-questions")],
))

COS.append(dict(
    slug="kakao", apt=False, name="카카오", h1="카카오 채용", eng="Kakao", type="대기업 · IT·플랫폼",
    title="카카오 채용 (신입크루 공채 일정·코딩테스트·전형 순서 정리)",
    desc="카카오는 2025년 9월 창사 첫 그룹 단위 신입 공채를 열었습니다. 접수 일정, 코딩테스트·면접 일정, 지원 규칙을 정리했습니다.",
    keywords="카카오 채용, 카카오 신입 공채, 카카오 신입크루, 카카오 코딩테스트, 카카오 채용 일정, 카카오그룹 채용",
    hero="카카오톡을 중심으로 한 플랫폼 기업. 2025년 9월 창사 이래 처음으로 그룹 단위 전 직군 신입 공채를 열었습니다.",
    official="https://www.kakaocorp.com/page/group/recruitment",
    answer="카카오는 <strong>2025년 9월 8~28일</strong>에 '2026년도 카카오그룹 신입크루 공채'를 열었습니다. 창사 이래 처음인 <strong>그룹 단위 전 직군 공채</strong>로, 카카오·카카오게임즈·카카오모빌리티·카카오뱅크·카카오엔터테인먼트·카카오페이 6개사가 참여했고 <strong>1개사만 지원</strong>할 수 있었습니다. 전형은 <strong>서류 → 코딩테스트(테크 직군, 서류와 함께) → 면접</strong> 순서였고, 합격자는 2026년 1월에 입사했습니다. 다음 공채 일정은 아직 확인되지 않았습니다.",
    sections=[
        ("공채 일정", "2026년도 카카오그룹 신입크루 공채 일정", table(
            ["단계", "일정"],
            [["지원서 접수", "2025년 9월 8일 14시 ~ 9월 28일 23:59"],
             ["코딩테스트(테크 직군)", "1차 10월 11일 · 2차 10월 26일"],
             ["서류 합격 발표", "11월 10일"],
             ["면접", "11월 3주 ~ 12월 1주"],
             ["최종 합격 → 입사", "12월 17일 → 2026년 1월 5일"]])
         + src([("카카오 보도자료(2025.9.3)", "https://www.kakaocorp.com/page/detail/11688?lang=KOR"),
                ("서울대 컴퓨터공학부 공지", "https://cse.snu.ac.kr/community/notice/24218"),
                ("바이라인네트워크", "https://byline.network/2025/09/03_2987372/"),
                ("아이뉴스24", "https://www.inews24.com/view/1882940")]), "schedule"),
        ("지원 규칙", "카카오 공채에서 놓치기 쉬운 것", ul(
            ["<strong>1개사만 지원</strong>: 2개사 이상 지원하면 모든 지원이 무효 처리됐습니다.",
             "<strong>모집 분야</strong>: 테크, 서비스비즈, 디자인, 스태프.",
             "<strong>코딩테스트는 서류 기간 중</strong>: 테크 직군은 서류 심사와 함께 코딩테스트를 봅니다. 서류 합격 발표 전에 시험이 먼저 있습니다.",
             "<strong>입문 교육은 그룹 공통</strong>: 그룹 단위 공채라 입문 교육을 함께 받습니다."])
         + src([("서울대 컴퓨터공학부 공지", "https://cse.snu.ac.kr/community/notice/24218"), ("카카오 보도자료", "https://www.kakaocorp.com/page/detail/11688?lang=KOR")]), "rules"),
        ("인사담당자 관점", "'AI 네이티브'를 뽑겠다는 말의 의미", f'<p {P}>카카오는 이 공채에서 <strong>AI 기술 활용에 익숙하고 적극적인 \'AI 네이티브\' 인재</strong>를 뽑겠다고 밝혔습니다(카카오 보도자료). 평가하는 쪽에서는 AI를 써 봤다는 사실보다 <strong>AI로 무엇을 다르게 만들었는지</strong>를 봅니다.</p>'
         + ul(["서비스비즈 직군이라면 AI로 기존 서비스의 불편을 어떻게 바꿀지 구체적인 제안을 준비하세요.",
               "테크 직군은 코딩테스트가 먼저입니다. 서류 작성과 코딩테스트 준비를 동시에 진행해야 합니다.",
               "관련 글: <a href=\"/blog/cover-letter-ai-experience\" " + G + ">자소서 AI 활용법</a>."])),
    ],
    faq=[("카카오 신입 공채는 언제 하나요?", "가장 최근에는 2025년 9월 8~28일에 2026년도 그룹 신입크루 공채를 열었습니다. 다음 공채 일정은 아직 확인되지 않았습니다."),
         ("카카오 공채는 여러 계열사에 지원할 수 있나요?", "아닙니다. 6개사 중 1개사만 지원할 수 있고, 중복 지원하면 모든 지원이 무효 처리됐습니다."),
         ("카카오 코딩테스트는 언제 보나요?", "테크 직군은 서류 심사 기간 중에 봤습니다. 2025년에는 1차 10월 11일, 2차 10월 26일이었습니다.")],
    related=[("자소서 AI 활용법", "/blog/cover-letter-ai-experience"), ("서류 결과 언제 나올까?", "/blog/document-result-notification"),
             ("최종면접 전략", "/blog/interview-final-strategy"), ("면접 자주 나오는 질문 50개", "/blog/interview-common-questions")],
))

COS.append(dict(
    slug="toss", apt=False, name="토스", h1="토스 채용", eng="Toss (Viva Republica)", type="핀테크 · 금융 플랫폼",
    title="토스 채용 (NEXT 개발자 챌린지 일정·전형·신입 지원 방법)",
    desc="토스는 정기 공채 대신 경력 3년 이하 개발자를 뽑는 NEXT 개발자 챌린지를 매년 엽니다. 연도별 일정과 전형을 정리했습니다.",
    keywords="토스 채용, 토스 신입 채용, 토스 NEXT 개발자 챌린지, 토스 코딩테스트, 토스 채용 일정, 비바리퍼블리카 채용",
    hero="금융 앱 토스를 운영하는 비바리퍼블리카와 토스뱅크·토스증권·토스페이먼츠 등 계열사. 정기 공채 대신 직무별 상시 채용과 챌린지형 전형을 운영합니다.",
    official="https://toss.im/career",
    answer="토스는 정기 신입 공채가 없고, 신입 개발자는 주로 <strong>'토스 NEXT 개발자 챌린지'</strong>로 뽑습니다. <strong>경력 3년 이하</strong>(경력 없어도 가능)를 대상으로 매년 열리며, 접수는 2023년 6월 말, 2024년 9월 말, 2025년 7월 29일에 시작됐습니다. 지원자 모두 <strong>온라인 코딩테스트나 과제 테스트</strong>를 먼저 보고, 이후 직무 인터뷰 → 문화 적합성 인터뷰 → 레퍼런스 체크로 이어집니다. 2026년 일정은 확인되지 않았습니다.",
    sections=[
        ("연도별 일정", "토스 NEXT 개발자 챌린지, 언제 열렸나", table(
            ["연도", "접수", "비고"],
            [["2023", "6월 28일 시작 ~ 7월 6일", ""],
             ["2024", "9월 24일 시작 ~ 10월 2일", "5개 법인, 최대 50명"],
             ["2025", "7월 29일 시작", "Server·Frontend·Android·iOS·Node.js 5개 분야"]])
         + src([("토스피드(2023)", "https://toss.im/tossfeed/article/2023-next-developer-challenge"), ("ITWorld(2023)", "https://www.itworld.co.kr/article/3560040/%ed%86%a0%ec%8a%a4-%ea%b2%bd%eb%a0%a5-3%eb%85%84-%ec%9d%b4%ed%95%98-%ea%b0%9c%eb%b0%9c%ec%9e%90-%ec%b1%84%ec%9a%a9-%ec%a0%84%ed%98%95-2023-%ed%86%a0%ec%8a%a4-%eb%84%a5%ec%8a%a4%ed%8a%b8.html"),
                ("토스피드(2024)", "https://toss.im/tossfeed/article/2024-TOSS-NEXT-DEVELOPER"), ("일간스포츠(2024.9.24)", "https://isplus.com/article/view/isp202409240035"),
                ("토스피드(2025)", "https://toss.im/tossfeed/article/2025next"), ("토스 뉴스룸(2025)", "https://toss.im/en-us/newsroom/2025NEXTDEVELOPER"),
                ("fintechtimes(2025)", "https://fintechtimes.co.kr/news/article.html?no=50342")]), "schedule"),
        ("전형", "NEXT 개발자 챌린지 전형 순서", table(
            ["단계", "내용"],
            [["① 서류 접수", "인적 사항·지원 분야·지원 법인 입력 + 이력서"],
             ["② 온라인 코딩테스트 / 과제 테스트", "지원자 전원 응시"],
             ["③ 사전 과제", "코딩테스트 통과자(2024년 기준)"],
             ["④ 직무 인터뷰 · 문화 적합성 인터뷰", ""],
             ["⑤ 레퍼런스 체크 → 입사", ""]])
         + src([("토스 NEXT 2024 안내 페이지", "https://toss.im/career/next-developer-2024"), ("토스피드(2024)", "https://toss.im/tossfeed/article/2024-TOSS-NEXT-DEVELOPER"), ("일간스포츠(2024.9.24)", "https://isplus.com/article/view/isp202409240035")])
         + ul(["학력·전공은 보지 않습니다(토스 NEXT 2024 안내 기준).", "디자이너는 포트폴리오 없이 과제로만 평가하는 '프로덕트 디자이너 챌린지'가 따로 열리기도 했습니다(2026년 6월 26일~7월 12일, 토스 채용 페이지)."]), "process"),
        ("인사담당자 관점", "이력보다 실력을 먼저 보는 전형", f'<p {P}>서류가 짧고 시험이 먼저라는 건, <strong>스펙 경쟁이 아니라 과제 결과로 승부</strong>한다는 뜻입니다. 대신 레퍼런스 체크까지 거치므로 과제와 인터뷰에서 말한 내용이 실제 경험과 맞아야 합니다.</p>'
         + ul(["코딩테스트는 언어 선택이 가능했던 해가 있으니 가장 익숙한 언어로 준비하세요.",
               "과제는 '돌아가는 코드'보다 <strong>왜 그렇게 설계했는지 설명</strong>이 인터뷰의 출발점이 됩니다.",
               "포트폴리오 정리는 <a href=\"/blog/portfolio-guide\" " + G + ">포트폴리오 만드는 법</a>을 참고하세요."])),
    ],
    faq=[("토스 신입 공채가 있나요?", "정기 신입 공채는 없습니다. 신입 개발자는 주로 매년 열리는 NEXT 개발자 챌린지로 뽑습니다."),
         ("토스 NEXT 개발자 챌린지 지원 자격은?", "경력 3년 이하 개발자이며 경력이 없어도 지원할 수 있습니다. 학력과 전공은 보지 않습니다."),
         ("토스 NEXT는 언제 열리나요?", "해마다 다릅니다. 접수 시작일은 2023년 6월 28일, 2024년 9월 24일, 2025년 7월 29일이었습니다.")],
    related=[("포트폴리오 만드는 법", "/blog/portfolio-guide"), ("자소서 AI 활용법", "/blog/cover-letter-ai-experience"),
             ("최종면접 전략", "/blog/interview-final-strategy"), ("면접 자주 나오는 질문 50개", "/blog/interview-common-questions")],
))

if __name__ == "__main__":
    for c in COS:
        print(build(c))
