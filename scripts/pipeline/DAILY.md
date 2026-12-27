# 매일 유입글 발행 절차 (예약 작업용)

## 0. 환경
```
mkdir -p /home/claude/work && cd /home/claude/work
git clone -q https://<PAT>@github.com/yunhouak-rgb/job3.git job3-site   # PAT는 프로젝트 지침
cp -r job3-site/scripts/pipeline/* /home/claude/work/
cd job3-site && git config user.name yunhouak-rgb && git config user.email yunhouak@gmail.com
```
- 이미지: `importlib`로 `/home/claude/work/autoimg/gen.py`를 `ag`로 불러온다 (gen.py와 이름 충돌 방지, specs/example_*.py 참고)
- 네이버 검색광고 키(.naver_ad.env)는 저장소에 없다. 있으면 searchad.py, 없으면 구글 자동완성 + pytrends로 측정하고 보고에 '네이버 절대 검색량 미확인'이라고 쓴다.

## 1. 글감 선정 (매일 1편)
- 아래 '발행 기록'과 사이트 전체 title을 grep해 중복 제외
- 우선순위: 제도·지원금·법 개정 변경(새해·시행일 임박) > 검색량 > 경쟁도 낮음
- 기존 글이 같은 키워드를 이미 다루면 새 글 대신 기존 글을 최신 기준으로 갱신(자기잠식 금지)

- **유입 구조(GA jobok 속성 537290648, 2026-11-24~12-21, 9,831세션)**: 네이버 약 63%, 빙 20%, 구글 4%, 챗GPT 3%. 구글 서치콘솔만 보고 글감·삭제를 판단하지 않는다
- 실제로 유입이 나는 유형: 도구·문제(인적성 100제, 취업운세), 서류 처리(이직확인서·퇴직증명서), 결과 대기(서류 발표·최종합격률·면접 신호). 같은 유형의 빈 키워드를 제도 변경 주제와 번갈아 고른다
- 새 글에 쿠팡 링크를 넣지 않는다(상위 9개 페이지 제거 비교 실험 중, 2027-01-05 판정)

## 2. 사실 검증 (예외 없음)
- 모든 수치·날짜: 공식 출처 + 독립 출처 2곳 이상 일치할 때만. 불일치·미확정은 숫자 빼고 '확정 전'으로
- 연도 없는 '상반기' 등은 원 발표 시점 확인. 원자료에 없는 추정값 금지(규칙 기반 예시 계산은 '예시' 명시)

## 3. 사이트 글 (jobok.co.kr)
- 제목: 핵심 키워드 맨 앞, 30~40자 / description 95자 이하 / 본문 2,000~2,800자 / 소제목 4~6(2개 이상 키워드) / 키워드 6~9회 / 표 1개 이상 / FAQ 3 / 이미지 4(1080 정사각, 밝은 파스텔, 캡션에 키워드)
- 문체: 담백한 합니다체, 극존칭·번역투 금지. 인사 실무 관점 한 단락(지어낸 경험 금지)
- specs/p_<slug>.py 작성 → build() → publish(hub, backlinks 3~4개: (slug, '<a href=..>문장</a>') 튜플)
- 금지: 진단 CTA 가격, 컨설팅·실명·좋은인재연구소 노출, 1350 '무료'
- audit.py 치명·경고 0, scripts/jscheck.py TOTAL 0 → OPERATIONS.md 기록 → commit(공동저자 트레일러) → pull --rebase → push → 45초 뒤 curl 200 → IndexNow

## 4. 네이버 블로그 원고 (당글)
- 같은 주제를 사이트 글과 문장이 겹치지 않게 새로 작성(body.txt), 블로그 규칙 동일, 끝에 사이트 글 링크
- 이미지 5장 새로 생성(<이름>-1..5.jpg) → `python3 naver_kit.py <폴더> <이름> "<제목>" "<태그>" naver-<이름>.html`
- 파일과 이미지를 사용자에게 전송 (네이버 업로드는 사용자가 함)

## 5. 보고 (한국어, 간결)
선정 키워드와 측정 근거, 사이트 글 링크, 블로그 원고 파일, 확인 못 한 것

## 발행 기록
- 2026-12-19 청년미래적금(youth-future-savings), K패스(kpass-modu-card), 연봉 실수령액표 2027, 2027 4대보험 요율표
- 2026-12-20 국민취업지원제도 2027 갱신 / 블로그 원고: 청년미래적금·K패스·국민취업지원제도
- 2026-12-22 중소기업 소득세 감면(sme-income-tax-reduction) / 블로그 원고: 중소기업 소득세 감면
- 2026-12-22 국민역량계좌(national-competency-account, 당일 발표 선점) / 실업급여 3편·퇴직금 계산기 2027 전환
- 2026-12-23 배우자 출산휴가(spouse-childbirth-leave) / 블로그 원고: 배우자 출산휴가
- 2026-12-24 청년일자리도약장려금 2027(youth-job-leap-incentive-2027) / 블로그 원고: 청년일자리도약장려금 2027
- 2026-12-25 정년연장 65세 법안(retirement-age-65-extension) / 블로그 원고: 정년연장 65세 법안
- 2026-12-26 경력증명서 발급 방법(career-certificate-guide, 서류 처리형) / 블로그 원고: 경력증명서 발급 방법
- 2026-12-27 육아휴직 급여 2027(parental-leave-pay-2027) / 블로그 원고: 육아휴직 급여 2027
- 2026-12-28 2027 공휴일 총정리(public-holidays-2027, 계절 수요+노동절·제헌절 첫 대체공휴일) / 블로그 원고: 2027 공휴일
