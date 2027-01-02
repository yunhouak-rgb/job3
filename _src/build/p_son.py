import json, os, datetime
from common import *
from p_main import IMG

WD = '월화수목금토일'
HOL = {'2027-01-01': '1월 1일', '2027-02-06': '설날 연휴', '2027-02-07': '설날', '2027-02-08': '설날 연휴', '2027-02-09': '대체공휴일',
       '2027-03-01': '삼일절', '2027-05-05': '어린이날', '2027-06-06': '현충일', '2027-08-15': '광복절', '2027-10-03': '개천절',
       '2027-10-09': '한글날', '2027-12-25': '성탄절'}


def son():
    D = json.load(open(os.path.join(os.path.dirname(__file__), 'son_data.json')))
    L27 = D['2027']; L26 = D['2026']
    def cell(x):
        d = datetime.date.fromisoformat(x[0]); w = WD[d.weekday()]
        we = d.weekday() >= 5 or x[0] in HOL
        lab = f"{d.month}월 {d.day}일({w})"
        return f'<span class="tag {"good" if we else "soso"}" title="음력 {x[1]}월 {x[2]}일">{lab}</span>'
    rows = ''
    for m in range(1, 13):
        ms = [x for x in L27 if int(x[0][5:7]) == m]
        lunar = ', '.join(f"{x[1]}/{x[2]}" for x in ms)
        rows += f'<tr><th>{m}월</th><td>{" ".join(cell(x) for x in ms)}<br><small class="note">음력 {lunar}</small></td><td>{len(ms)}일</td></tr>'
    wk = [x for x in L27 if datetime.date.fromisoformat(x[0]).weekday() >= 5]
    hol = [x for x in L27 if x[0] in HOL]
    dec26 = ' '.join(cell(x) for x in L26)
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-fan','hero-img','손없는날 호랭이')}<p style="color:var(--sub);margin:0">이사·입주·개업 날짜 잡을 때, 2027년 손없는날을 한 번에 봐요</p></div>
<section class="card answer"><p><b>2027년 손없는날은 모두 {len(L27)}일이에요.</b> 손없는날은 음력 날짜 끝자리가 9나 0인 날(9·10·19·20·29·30일)이에요. 이 중 토·일요일은 {len(wk)}일이고, 공휴일과 겹치는 날은 {", ".join(HOL[x[0]] + "(" + x[0][5:7].lstrip("0") + "/" + x[0][8:].lstrip("0") + ")" for x in hol)}이에요.</p></section>
<section class="card"><h2 class="mt0">📅 내 이사 날짜, 손없는날일까?</h2>
<label class="f" for="sd">날짜 (양력)</label><input class="in" type="date" id="sd" min="2026-12-01" max="2027-12-31">
<div style="margin-top:12px"><button class="btn w" onclick="chk()">손없는날 확인 🔎</button></div><div id="so"></div></section>
<section class="card"><h2 class="mt0">2027 손없는날 1월~12월</h2><p class="note">분홍색은 주말·공휴일과 겹치는 날이에요. 이사 수요가 몰리니 일찍 예약하세요.</p>
<div style="overflow-x:auto"><table class="gtable"><thead><tr><th>월</th><th>손없는날 (양력)</th><th>개수</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section class="card center" style="background:#fbe6df"><h2 class="mt0">손 없는 날이어도 나와 부딪히면 피해요</h2><p>생일을 넣으면 내 띠와 태어난 날에 맞는 이사·계약·개업 날짜를 골라 드려요.</p><a class="btn gold w" href="/good-day" onclick="MG.ev('mg_more',{{p:'gd',from:'son'}})">내 좋은 날 무료로 보기</a></section>
<section class="card"><h2 class="mt0">2026년 12월 남은 손없는날</h2><p>{dec26}</p></section>
<section class="card"><h2 class="mt0">🧧 2027년, 이사보다 먼저 볼 것</h2><p>손없는날은 날짜만 보는 방법이에요. 내 띠와 사주로 보는 2027년 흐름은 따로 확인해 보세요.</p>
<div class="g4"><a class="tile t-pink" href="/2027">{IMG('tg-fan')}<b>2027 신년운세</b><small>좋은 달 미리 보기</small></a><a class="tile t-mint" href="/tti/rat">{IMG('tg-fan')}<b>띠별 운세</b><small>12띠 2027</small></a><a class="tile t-lav" href="/tojeong">{IMG('tg-fan')}<b>토정비결</b><small>2027 무료</small></a><a class="tile t-yel" href="/column/samjae-2027">{IMG('tg-fan')}<b>2027 삼재</b><small>삼재띠 확인</small></a></div></section>
<section class="card prose"><h2 class="mt0">손없는날 뜻과 계산 방법</h2>
<p>'손'은 날짜와 방위를 따라 옮겨 다니며 사람의 일을 방해한다고 여긴 민속의 존재예요. 손이 어느 방위에도 머물지 않는 날을 손없는날이라 부르고, 이사·혼례·개업처럼 큰일을 시작하는 날로 골라 왔어요.</p>
<p>계산은 간단해요. 양력 날짜를 음력으로 바꾼 뒤, 음력 일자의 끝자리가 9나 0이면 손없는날이에요. 음력으로 작은달(29일까지)에는 30일이 없어서 그달 손없는날이 하루 적어요.</p>
<p class="note">이 표는 한국천문연구원 음양력 기준으로 양력↔음력을 변환해 계산했어요. 손없는날은 민속 풍습이에요. 참고용으로 봐 주세요.</p></section>'''
    data = json.dumps({x[0]: [x[1], x[2]] for x in L26 + L27}, ensure_ascii=False)
    js = '''<script>var SD=''' + data + ''';
function chk(){var v=MG.$('sd').value;if(!v){alert('날짜를 골라 주세요');return;}var d=new Date(v+'T00:00:00'),w='일월화수목금토'[d.getDay()],x=SD[v],h;
 if(x){h='<div class="card fade" style="margin-top:12px"><h3 class="mt0">🎉 손없는날이에요</h3><p>'+v.slice(5,7).replace(/^0/,'')+'월 '+v.slice(8).replace(/^0/,'')+'일('+w+')은 음력 '+x[0]+'월 '+x[1]+'일이에요.</p></div>';}
 else{var near=Object.keys(SD).filter(function(k){return Math.abs((new Date(k+'T00:00:00')-d)/864e5)<=6;}).sort(function(a,b){return Math.abs(new Date(a)-d)-Math.abs(new Date(b)-d);}).slice(0,3);
  h='<div class="card fade" style="margin-top:12px"><h3 class="mt0">손없는날이 아니에요</h3><p>가까운 손없는날: '+(near.length?near.map(function(k){var q=new Date(k+'T00:00:00');return '<b>'+(q.getMonth()+1)+'/'+q.getDate()+'('+'일월화수목금토'[q.getDay()]+')</b>';}).join(', '):'일주일 안에 없어요')+'</p></div>';}
 MG.$('so').innerHTML=h;MG.ev('mg_son_check',{hit:x?1:0});}
</script>'''
    faq = [('2027년 손없는날은 며칠인가요?', f'음력 끝자리가 9나 0인 날을 양력으로 바꾸면 2027년에는 모두 {len(L27)}일이에요.'),
           ('손없는날은 음력 며칠인가요?', '매달 음력 9일·10일·19일·20일·29일·30일이에요. 작은달에는 30일이 없어요.'),
           ('2027년 1월 손없는날은 언제인가요?', '1월 6일(수)·7일(목)·16일(토)·17일(일)·26일(화)·27일(수)이에요.'),
           ('손없는날에 이사하면 비용이 더 드나요?', '손없는날은 이사 수요가 몰리는 날이라 예약이 빨리 마감될 수 있어요. 견적은 업체마다 다르니 여러 곳을 비교해 보세요.')]
    return page('/son-eomneun-nal', '2027 손없는날 달력 — 1월 손없는날부터 이사 날짜 정리 | 운세보는 호랭이', f'2027년 손없는날 {len(L27)}일을 1월부터 12월까지 양력·음력·요일로 정리했어요. 주말 손없는날, 2026년 12월 남은 손없는날, 내 이사 날짜 손없는날 확인까지.', '2027 손없는날 📅 이사 날짜', body, js, faq, [('2027 손없는날', '/son-eomneun-nal')], og_title='2027 손없는날 한눈에 📅', kw='손없는날,손없는날 2027,2027 손없는날,손없는날 이사,손없는날 달력,이사 손없는날')


def pages():
    return {'son-eomneun-nal.html': son()}
