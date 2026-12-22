import json
from common import *
from p_main import IMG

KUJI = [  # (등급, 문구)
 ('대길', '미뤄 둔 일을 시작하기 딱 좋은 날입니다. 오늘 첫걸음이 생각보다 멀리 갑니다.'),
 ('대길', '기다리던 연락이 옵니다. 먼저 안부를 건네면 더 빨리 닿습니다.'),
 ('대길', '작은 행운이 연달아 찾아옵니다. 오늘은 평소보다 한 번 더 웃어 보세요.'),
 ('대길', '노력한 만큼 인정받는 날입니다. 내 성과를 조금 더 드러내도 괜찮습니다.'),
 ('대길', '뜻밖의 돈이나 선물이 생깁니다. 받은 만큼 작게라도 나누면 복이 커집니다.'),
 ('중길', '사람 사이에 운이 있습니다. 오랜만에 만나는 사람이 좋은 소식을 줍니다.'),
 ('중길', '어제 고민하던 문제의 답이 오늘 산책 중에 떠오릅니다.'),
 ('중길', '계획대로 흘러가는 하루입니다. 순서만 지키면 됩니다.'),
 ('중길', '배우고 싶던 것을 시작하기 좋은 날입니다. 10분만 투자해 보세요.'),
 ('중길', '정리할수록 운이 들어옵니다. 책상 위 하나만 치워도 좋습니다.'),
 ('소길', '서두르지 않으면 실수가 없습니다. 오늘은 한 박자 느리게 가세요.'),
 ('소길', '작은 칭찬 하나가 하루를 바꿉니다. 먼저 칭찬해 보세요.'),
 ('소길', '익숙한 길보다 새로운 길에서 기분 좋은 일을 만납니다.'),
 ('소길', '따뜻한 음식이 행운을 부릅니다. 점심은 든든하게 드세요.'),
 ('소길', '오늘 한 약속은 꼭 지키세요. 신뢰가 다음 기회를 데려옵니다.'),
 ('말길', '지금은 씨앗을 심는 때입니다. 결과는 조금 늦게 옵니다.'),
 ('말길', '큰 결정은 하루만 미루세요. 내일 더 좋은 답이 보입니다.'),
 ('말길', '말보다 행동이 통하는 날입니다. 설명보다 보여 주세요.'),
 ('말길', '피곤함이 운을 가립니다. 오늘은 일찍 자는 것이 최고의 개운법입니다.'),
 ('흉', '지갑과 휴대폰을 한 번 더 확인하세요. 조심하면 아무 일 없이 지나갑니다.'),
 ('흉', '말 한마디가 오해를 부를 수 있습니다. 보내기 전 한 번 더 읽어 보세요.'),
 ('흉', '무리한 지출을 피하세요. 오늘 참은 돈이 다음 달 웃음이 됩니다.'),
]
COOKIE = ['당신이 망설이는 그 일, 생각보다 잘 될 거예요.', '오늘 만나는 사람 중에 귀인이 있습니다.', '작은 친절이 큰 행운으로 돌아옵니다.',
 '지금의 고민은 3일 안에 풀립니다.', '새로운 시작에 행운의 바람이 붑니다.', '웃는 얼굴에 복이 먼저 찾아옵니다.', '오래 기다린 소식이 곧 도착합니다.',
 '당신의 꾸준함이 곧 빛을 봅니다.', '오늘은 직감을 믿어도 좋은 날입니다.', '잃어버린 줄 알았던 것을 되찾게 됩니다.', '좋아하는 일에 시간을 쓰면 운이 따라옵니다.',
 '먼저 연락하는 쪽이 이기는 날입니다.', '행운의 숫자는 오늘 처음 보는 숫자입니다.', '쉬어 가는 것도 앞으로 가는 방법입니다.', '감사하다는 말이 문을 열어 줍니다.',
 '오늘 고른 선택이 내일의 지름길이 됩니다.', '계획에 없던 즐거움이 기다립니다.', '당신을 응원하는 사람이 생각보다 많습니다.', '작은 성공을 오늘 축하하세요.', '좋은 일은 겹쳐서 옵니다.']
GRADE = {'대길': ('#ff6f91', '가장 좋은 운'), '중길': ('#f5a142', '좋은 운'), '소길': ('#5cb88a', '작은 행운'), '말길': ('#7c8ad6', '천천히 오는 운'), '흉': ('#8a7b91', '조심하면 괜찮은 운')}


def game():
    kl = ''.join(f'<li><b style="color:{GRADE[g][0]}">{g}</b> {t}</li>' for g, t in KUJI)
    cl = ''.join(f'<li>{t}</li>' for t in COOKIE)
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-fan', 'hero-img', '운세 뽑기 호랭이')}<p style="color:var(--sub);margin:0">하루에 한 번, 오늘의 운을 뽑아 보세요</p></div>
<section class="card center"><div class="seg" style="justify-content:center;margin-bottom:12px"><label><input type="radio" name="gm" value="k" checked onchange="gsw()"> 🎋 운세 뽑기</label><label><input type="radio" name="gm" value="c" onchange="gsw()"> 🥠 포춘쿠키</label></div>
<div id="gk"><div id="box" class="kbox" onclick="kuji()"><div class="kstick"></div><b>운세통</b><small>눌러서 흔들기</small></div></div>
<div id="gc" style="display:none"><div id="ck" class="ck" onclick="ckOpen()">🥠<small>눌러서 쪼개기</small></div></div>
<div id="gout"></div></section>
<section class="card prose"><h2 class="mt0">운세 뽑기는 어떻게 하나요?</h2><p><b>운세 뽑기</b>는 통을 흔들어 나온 막대 번호로 그날의 운을 점치는 놀이입니다. 일본 신사의 오미쿠지와 비슷한 방식으로, 대길·중길·소길·말길·흉 다섯 단계로 나옵니다. 운세보는 호랭이 운세 뽑기는 하루에 한 번만 뽑히고, 같은 날 다시 눌러도 같은 결과가 나옵니다. 자정이 지나면 새로 뽑을 수 있습니다.</p>
<p>포춘쿠키는 과자를 쪼개 안에 든 쪽지로 운을 보는 놀이입니다. 한 줄짜리 응원 문구라 가볍게 즐기기 좋습니다.</p>
<h2>운세 뽑기 등급 뜻</h2><table class="t"><tr><th>등급</th><th>뜻</th></tr>{''.join(f'<tr><td><b style="color:{c}">{g}</b></td><td>{d}</td></tr>' for g, (c, d) in GRADE.items())}</table>
<p>흉이 나와도 걱정할 필요는 없습니다. 오미쿠지 풍습에서는 좋지 않은 쪽지를 신사에 묶어 두고 가는 것처럼, 조심할 점을 미리 알려 주는 운으로 받아들이면 됩니다.</p>
<h2>운세 뽑기 문구 모음 ({len(KUJI)}개)</h2><ul class="note">{kl}</ul>
<h2>포춘쿠키 문구 모음 ({len(COOKIE)}개)</h2><ul class="note">{cl}</ul>
<p class="note">문구는 운세보는 호랭이가 직접 썼습니다. 모임 이벤트나 손글씨 쪽지에 자유롭게 쓰셔도 됩니다.</p></section>
<section class="card"><h2 class="mt0">오늘 운을 더 자세히 보려면</h2><div class="g4"><a class="tile t-pink" href="/today">{IMG('tg-fan')}<b>오늘의 운세</b><small>생년월일로</small></a><a class="tile t-lav" href="/tarot">{IMG('tg-fan')}<b>타로 한 장</b><small>무료</small></a><a class="tile t-mint" href="/bujeok">{IMG('tg-bag')}<b>행운 부적</b><small>흉이 나왔다면</small></a><a class="tile t-yel" href="/2027">{IMG('tg-fan')}<b>2027 신년운세</b><small>1년 흐름</small></a></div></section>'''
    css = '<style>.kbox{width:170px;height:210px;margin:90px auto 0;border-radius:28px 28px 40px 40px;background:linear-gradient(180deg,#ffd8e4,#ffb3c8);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:22px;cursor:pointer;position:relative;box-shadow:0 10px 24px rgba(240,120,160,.25);user-select:none}.kbox b{font-family:Jua,sans-serif;font-size:26px;color:#a8364a}.kbox small{color:#a8364a}.kstick{position:absolute;top:-34px;width:14px;height:70px;border-radius:7px;background:#f6e0b5;border:2px solid #d9b77a;transition:top .4s}.kbox.shake{animation:sh .12s 7}.kbox.done .kstick{top:-80px}@keyframes sh{0%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}100%{transform:rotate(0)}}.ck{font-size:110px;cursor:pointer;user-select:none;line-height:1.1}.ck small{display:block;font-size:14px;color:var(--sub)}.ck.crack{animation:sh .12s 5}.kres{margin-top:16px;border-radius:20px;padding:18px;background:#fff;border:2px solid #f6dbe6}.kres .gd{font-family:Jua,sans-serif;font-size:48px;line-height:1}</style>'
    js = '<script>var K=' + json.dumps(KUJI, ensure_ascii=False) + ',C=' + json.dumps(COOKIE, ensure_ascii=False) + ',G=' + json.dumps({k: v[0] for k, v in GRADE.items()}, ensure_ascii=False) + r''';
function seed(t){var d=new Date(),s=d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate(),id='';try{id=localStorage.getItem('mg_uid')||'';if(!id){id=String(Math.random()).slice(2,10);localStorage.setItem('mg_uid',id);}}catch(e){id='0';}var h=0,x=t+s+id;for(var i=0;i<x.length;i++)h=(h*31+x.charCodeAt(i))>>>0;return h;}
function gsw(){var c=document.querySelector('input[name=gm]:checked').value==='c';MG.$('gk').style.display=c?'none':'';MG.$('gc').style.display=c?'':'none';MG.$('gout').innerHTML='';}
function kuji(){var b=MG.$('box');if(b.classList.contains('shake'))return;b.classList.remove('done');b.classList.add('shake');setTimeout(function(){b.classList.remove('shake');b.classList.add('done');var i=seed('k')%K.length,r=K[i];window._r=r;
MG.$('gout').innerHTML='<div class="kres fade"><p class="note">오늘의 운세 뽑기 · '+(i+1)+'번 막대</p><div class="gd" style="color:'+G[r[0]]+'">'+r[0]+'</div><p style="font-size:17px">'+r[1]+'</p><button class="btn w" onclick="kshare()">결과 카드 저장·공유</button>'+(r[0]==='흉'||r[0]==='말길'?'<p class="note" style="margin-top:10px">운이 아쉽다면 → <a href="/bujeok">내 사주 맞춤 행운 부적</a></p>':'<p class="note" style="margin-top:10px">오늘 하루 흐름이 궁금하다면 → <a href="/today">오늘의 운세</a></p>')+'</div>';MG.ev('mg_kuji',{g:r[0]});},900);}
function ckOpen(){var c=MG.$('ck');c.classList.add('crack');setTimeout(function(){c.classList.remove('crack');c.innerHTML='🥠✨<small>오늘의 쪽지</small>';var t=C[seed('c')%C.length];window._r=['포춘쿠키',t];
MG.$('gout').innerHTML='<div class="kres fade"><p class="note">오늘의 포춘쿠키</p><p style="font-size:20px;font-weight:700">"'+t+'"</p><button class="btn w" onclick="kshare()">결과 카드 저장·공유</button></div>';MG.ev('mg_cookie',{});},700);}
function kshare(){var r=window._r;MG.shareCard({img:'/img/tg-fan.webp',kicker:'오늘의 운세 뽑기',title:r[0],sub:'운세보는 호랭이에서 하루 한 번',lines:[r[1]],path:'/unse-ppopgi'});MG.ev('mg_share',{page:'ppopgi'});}
</script>'''
    faq = [('운세 뽑기는 하루에 몇 번 할 수 있나요?', '하루에 한 번입니다. 같은 날 다시 뽑아도 같은 결과가 나오고, 자정이 지나면 새로 뽑을 수 있습니다.'),
           ('운세 뽑기 등급은 어떻게 되나요?', '대길·중길·소길·말길·흉 다섯 단계입니다.'),
           ('포춘쿠키 문구를 써도 되나요?', '네. 이 페이지의 운세 뽑기 문구와 포춘쿠키 문구는 모임 이벤트나 쪽지에 자유롭게 쓸 수 있습니다.')]
    return page('/unse-ppopgi', '운세 뽑기 무료 — 오늘의 운세 뽑기·포춘쿠키 문구 | 운세보는 호랭이',
                '무료 운세 뽑기 게임. 운세통을 흔들어 오늘의 운(대길·중길·소길·말길·흉)을 뽑고, 포춘쿠키를 쪼개 오늘의 쪽지를 받아 보세요. 운세 뽑기 문구·포춘쿠키 문구 모음까지.',
                '운세 뽑기 🎋 포춘쿠키', css + body, js, faq, [('운세 뽑기', '/unse-ppopgi')], og_title='오늘 내 운은 대길일까? 🎋', kw='운세 뽑기,운세 뽑기 사이트,오늘의 운세 뽑기,포춘쿠키,포춘쿠키 문구,운세 뽑기 문구,운세 게임', og_img='/img/og/unse-ppopgi.jpg')


def pages():
    return {'unse-ppopgi.html': game()}
