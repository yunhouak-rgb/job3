import json, os, datetime, calendar
from common import *

HOL = {'01-01': '1월1일', '02-06': '설 연휴', '02-07': '설날', '02-08': '설 연휴', '02-09': '대체공휴일', '03-01': '삼일절', '05-01': '노동절', '05-03': '대체공휴일',
       '05-05': '어린이날', '05-13': '부처님오신날', '06-06': '현충일', '07-17': '제헌절', '07-19': '대체공휴일', '08-15': '광복절', '08-16': '대체공휴일',
       '09-14': '추석 연휴', '09-15': '추석', '09-16': '추석 연휴', '10-03': '개천절', '10-04': '대체공휴일', '10-09': '한글날', '10-11': '대체공휴일',
       '12-25': '성탄절', '12-27': '대체공휴일'}


def month_html(m, son):
    cal = calendar.Calendar(firstweekday=6)
    rows = ''
    for wk in cal.monthdayscalendar(2027, m):
        tds = ''
        for i, d in enumerate(wk):
            if not d:
                tds += '<td></td>'
                continue
            k = f'{m:02d}-{d:02d}'
            cls = 'r' if (i == 0 or k in HOL) else ('b' if i == 6 else '')
            tds += f'<td class="{cls}">{d}{"<small>" + HOL[k] + "</small>" if k in HOL else ""}{"<i title=손없는날></i>" if k in son else ""}</td>'
        rows += f'<tr>{tds}</tr>'
    return f'<div class="mcal"><h3>2027년 {m}월</h3><table><tr><th class="r">일</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th class="b">토</th></tr>{rows}</table></div>'


def cal_page():
    S = json.load(open(os.path.join(os.path.dirname(__file__), 'son_data.json')))
    son = {x[0][5:] for x in S['2027']}
    months = ''.join(month_html(m, son) for m in range(1, 13))
    body = f'''<section class="card prose noprint"><p><b>2027 달력</b>을 공휴일·대체공휴일·손없는날까지 표시해 한 페이지에 모았습니다. 빨간 날짜는 일요일과 공휴일, 보라 점은 손없는날입니다. 아래 버튼으로 바로 인쇄하거나 PDF로 받아 쓸 수 있습니다.</p>
<div class="g2"><a class="btn w" href="/files/2027-calendar.pdf" download onclick="MG.ev('mg_cal_pdf',{{}})">📄 2027 달력 PDF 받기</a><button class="btn w ghost" onclick="MG.ev('mg_cal_print',{{}});window.print()">🖨 바로 인쇄</button></div>
<p class="note">2027년 실제 쉬는 공휴일은 72일, 대체공휴일은 7일입니다(우주항공청 2027년 월력요항 기준). 날짜별 설명은 <a href="/column/holidays-2027">2027 공휴일 총정리</a>에서 볼 수 있습니다.</p></section>
<section class="card"><div class="mgrid">{months}</div><p class="note">● 손없는날(음력 끝자리 9·0) · 음력 변환: 한국천문연구원 기준</p></section>
<section class="card prose noprint"><h2 class="mt0">2027 달력 한눈에 보기</h2><ul><li><b>설날</b> 2월 7일(일), 연휴 2월 6~8일, 대체공휴일 2월 9일 — <a href="/column/seollal-2027">2027 설날 총정리</a></li><li><b>추석</b> 9월 15일(수), 연휴 9월 14~16일 — <a href="/column/chuseok-2027">2027 추석 총정리</a></li><li><b>대체공휴일 7일</b> — 2월 9일, 5월 3일, 7월 19일, 8월 16일, 10월 4일, 10월 11일, 12월 27일</li><li><b>손없는날</b> 1년에 68일 — <a href="/son-eomneun-nal">2027 손없는날 달력</a></li></ul>
<h2>2027년은 어떤 해?</h2><p>2027년은 60갑자로 정미년, 붉은 양의 해입니다. 띠는 입춘(2월 4일 오전 10시 46분)을 기준으로 바뀝니다. 내 2027년 흐름은 <a href="/2027">2027 신년운세</a>에서 볼 수 있습니다.</p></section>'''
    css = '<style>.mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}.mcal h3{margin:4px 0 6px;font-size:16px}.mcal table{width:100%;border-collapse:collapse;table-layout:fixed}.mcal th{font-size:12px;color:var(--sub);padding:2px}.mcal td{vertical-align:top;height:44px;font-size:13px;font-weight:700;padding:3px;border-top:1px solid #f3e3ea;position:relative}.mcal td small{display:block;font-size:9px;font-weight:500;line-height:1.1;color:#d4567a}.mcal .r{color:#e0466f}.mcal .b{color:#4f6bd6}.mcal td i{position:absolute;left:4px;bottom:4px;width:6px;height:6px;border-radius:50%;background:#7c6cd6}.g2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.btn.ghost{background:#fff;color:var(--pink,#d4567a);border:2px solid #f6c9d8}@media print{header,footer,nav,.noprint,.crumbs,.faq,section.card:not(:has(.mgrid)){display:none!important}.mgrid{grid-template-columns:repeat(3,1fr)}body{background:#fff}}</style>'
    faq = [('2027 달력 공휴일은 며칠인가요?', '실제로 쉬는 공휴일은 72일이고, 대체공휴일은 7일입니다.'),
           ('2027 달력 PDF는 어디서 받나요?', '이 페이지의 "2027 달력 PDF 받기" 버튼으로 무료로 받을 수 있습니다.'),
           ('2027년은 무슨 해인가요?', '정미년, 붉은 양의 해입니다.')]
    return page('/calendar-2027', '2027 달력 — 공휴일·대체공휴일·손없는날 포함 (PDF 무료) | 운세보는 호랭이',
                '2027 달력 공휴일 포함 무료 PDF. 설날·추석 연휴, 대체공휴일 7일, 손없는날까지 표시한 2027년 12개월 달력을 한 페이지에서 보고 바로 인쇄하거나 PDF로 받을 수 있습니다.',
                '2027 달력 (공휴일 포함) 🗓', css + body, '', faq, [('2027 달력', '/calendar-2027')], og_title='2027 달력, 빨간날 한눈에 🗓', kw='2027 달력,2027 달력 공휴일,2027 달력 pdf,2027 달력 공휴일 포함,2027 달력 한국', og_img='/img/og/calendar-2027.jpg')


def pages():
    return {'calendar-2027.html': cal_page()}
