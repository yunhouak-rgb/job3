from common import *
from p_zodiac import ZN, ZS, REL, SAM, MG_GZ

# 영상(내 출생연도는 합? 무난? 속도 조절?)과 같은 묶음
GRP = {6: 0, 11: 0, 3: 0, 2: 1, 4: 1, 5: 1, 7: 1, 8: 1, 9: 1, 0: 2, 1: 2, 10: 2}
GN = [('합이 드는 해', '사람 덕을 보기 쉬운 흐름', '#d23b3b', '#fff0ee'), ('무난한 해', '내 페이스대로 가기 좋은 흐름', '#26804f', '#eefaf2'), ('속도 조절하는 해', '서두르지 않으면 되는 흐름', '#6b46a8', '#f5f0ff')]
DO = [
 ('서운한 일은 그날 짧게 풀기', '넘겨짚고 보내는 늦은 밤 메시지'),
 ('이사·이직은 두 곳 이상 비교하고 정하기', '화난 날 내리는 큰 결정'),
 ('하던 일의 범위를 한 뼘 넓혀 보기', '혼자 다 떠안는 습관'),
 ('소개·모임 자리에 한 번은 나가 보기', '정에 이끌린 보증이나 돈거래'),
 ('미뤄 둔 정리와 점검 끝내기', '남의 속도와 비교하기'),
 ('이미 시작한 일에 속도 붙이기', '분위기만 보고 벌이는 새 일'),
 ('같이 할 사람 찾기, 협업·계약 이야기 꺼내기', '좋은 말만 듣고 하는 서명'),
 ('건강검진과 생활 리듬부터 챙기기', '무리한 약속 여러 개 잡기'),
 ('배우던 것 하나를 끝까지 마무리하기', '여러 개를 한꺼번에 시작하기'),
 ('돈과 문서를 한곳에 모아 정리하기', '작은 말 한마디로 버티는 신경전'),
 ('약속·일정·서류는 한 번 더 확인하기', '구두로만 한 약속'),
 ('먼저 연락하고 먼저 부탁해 보기', '들어온 만큼 바로 쓰기'),
]


def year_page():
    ys = list(range(1940, 2021))
    dec = sorted({y // 10 * 10 for y in ys})
    tabs = ''.join(f'<button type="button" data-d="{d}" onclick="dec({d})">{str(d)[2:]}년대</button>' for d in dec if d < 2020)
    tabs = tabs.replace('>00년대', '>2000년대').replace('>10년대', '>2010년대')
    table = ''
    for g, (n, s, c, b) in enumerate(GN):
        rows = ''
        for z in [z for z in ([6, 11, 3] if g == 0 else [2, 4, 5, 8, 9, 7] if g == 1 else [1, 0, 10])]:
            yy = [y for y in ys if (y - 4) % 12 == z and y >= 1946]
            rows += f'<tr><td><a href="/tti/{ZS[z]}">{ZN[z]}띠</a></td><td>{" · ".join(map(str, yy))}</td></tr>'
        table += f'<h3 style="color:{c}">{n}</h3><table class="t ztable"><tr><th>띠</th><th>출생연도</th></tr>{rows}</table>'
    body = f'''<style>
.ydec{{display:flex;gap:6px;overflow-x:auto;padding:2px 0 10px;scrollbar-width:none}}.ydec button{{flex:none;border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:11px 16px;font:inherit;font-weight:700;color:var(--ink);cursor:pointer}}.ydec button.on{{background:#22304d;color:#fff;border-color:#22304d}}
.ygrid{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}.ygrid button{{border:1.5px solid #f0ddd0;background:#fff;border-radius:16px;padding:12px 0;font:inherit;font-size:1.22rem;font-weight:800;color:var(--ink);cursor:pointer;line-height:1.2}}.ygrid button small{{display:block;font-size:.76rem;font-weight:600;color:var(--sub)}}.ygrid button.on{{border-color:#e8654f;background:#fff4ef;box-shadow:0 0 0 2px #e8654f inset}}
.yres{{border-radius:22px;padding:16px;margin-top:16px}}.yres .top{{display:flex;align-items:center;gap:12px}}.yres .top img{{width:104px;height:auto;flex:none}}.yres .top b.g{{font-family:Jua;font-weight:400;font-size:1.5rem;display:block;line-height:1.25}}
.mdsel{{display:flex;gap:8px}}.mdsel select{{flex:1;font:inherit;font-size:1.1rem;padding:13px 10px;border:2px solid var(--line);border-radius:14px;background:#fff;color:var(--ink)}}
</style>
<div class="center"><img class="hero-img" src="/img/tg-fan.webp" width="190" height="175" alt="부채 든 호랑이"></div>
<p class="center" style="color:var(--sub);margin:4px 0 0">태어난 해만 누르세요. 합인지, 무난인지, 속도 조절인지 바로 나와요</p>
<section class="card"><div class="ydec" id="dec">{tabs}</div><div class="ygrid" id="yg"></div>
<label class="chk" style="margin-top:12px"><input type="checkbox" id="early" onchange="if(Y)pick(Y)"> 1월 1일~입춘(2월 4일 무렵) 전에 태어났어요</label>
<div id="yo" aria-live="polite"></div></section>
<section class="card prose"><h2 class="mt0">띠별 운세 자세히 보기</h2><p>띠를 누르면 출생연도별 풀이와 좋은 달, 궁합, 삼재를 볼 수 있어요.</p><p class="ychips"><a class="chip" href="/tti/rat">쥐띠</a> <a class="chip" href="/tti/ox">소띠</a> <a class="chip" href="/tti/tiger">호랑이띠</a> <a class="chip" href="/tti/rabbit">토끼띠</a> <a class="chip" href="/tti/dragon">용띠</a> <a class="chip" href="/tti/snake">뱀띠</a> <a class="chip" href="/tti/horse">말띠</a> <a class="chip" href="/tti/goat">양띠</a> <a class="chip" href="/tti/monkey">원숭이띠</a> <a class="chip" href="/tti/rooster">닭띠</a> <a class="chip" href="/tti/dog">개띠</a> <a class="chip" href="/tti/pig">돼지띠</a></p></section>
<section class="card prose"><h2 class="mt0">2027년 출생연도별 한눈에 보기</h2><p>2027년은 양(未)의 해예요. 전통 띠 관계에서 양과 합이 드는 띠는 말·돼지·토끼, 부딪히거나 어긋난다고 보는 띠는 소·쥐·개예요. 나머지는 뚜렷한 합이나 충이 없는 띠와 자기 띠의 해를 맞은 양띠예요.</p>{table}
<p class="note">1월 1일부터 입춘 전에 태어난 사람은 앞 해의 띠로 봐요. 입춘 날짜는 해마다 2월 3~5일 사이로 달라요.</p></section>'''
    faq = [('2027년에 합이 드는 출생연도는 언제인가요?', '말띠(1954·1966·1978·1990·2002년생), 돼지띠(1959·1971·1983·1995·2007년생), 토끼띠(1963·1975·1987·1999·2011년생)예요. 말은 양과 육합, 돼지와 토끼는 양과 삼합으로 봐요.'),
           ('부딪히는 띠면 나쁜 해인가요?', '그렇지 않아요. 충은 이동과 변화가 커진다는 뜻으로 읽어요. 이사·이직처럼 바꾸고 싶던 일이 있었다면 계기가 되기도 해요. 띠는 태어난 해 하나만 본 것이라 태어난 날까지 봐야 달마다의 흐름이 나와요.'),
           ('같은 띠인데 왜 운이 다른가요?', '사주에서는 태어난 날의 글자(일주)가 나를 가장 잘 보여 준다고 봐요. 그래서 같은 해에 태어나도 생일이 다르면 좋은 달이 달라져요.'),
           ('2027년 삼재는 무슨 띠인가요?', '돼지·토끼·양띠예요. 2025년에 들어온 삼재가 2027년에 끝나는 날삼재로 봐요.')]
    data = json.dumps({'zn': ZN, 'zs': ZS, 'rel': [r[1] for r in REL], 'rn': [r[0] for r in REL], 'do': DO, 'g': [GRP[i] for i in range(12)], 'gn': GN}, ensure_ascii=False)
    js = '<script>var YD=' + data + r''';
var Y=0,DC=0;
function dec(d){DC=d;document.querySelectorAll('#dec button').forEach(function(b){var o=+b.dataset.d===d;b.classList.toggle('on',o);if(o)b.parentNode.scrollLeft=b.offsetLeft-b.parentNode.offsetLeft-90;});
 var h='';for(var y=d;y<Math.min(d+10,2021)||(d===2010&&y<=2020);y++){h+='<button type="button" data-y="'+y+'" class="'+(y===Y?'on':'')+'" onclick="pick('+y+',1)">'+y+'<small>'+YD.zn[(y-4)%12]+'띠</small></button>';}MG.$('yg').innerHTML=h;}
function pick(y,go){Y=y;document.querySelectorAll('#yg button').forEach(function(b){b.classList.toggle('on',+b.dataset.y===y);});
 var e=MG.$('early').checked,zy=e?y-1:y,z=(zy-4)%12,g=YD.g[z],G=YD.gn[g],sam=z===3||z===7||z===11,md='';
 for(var m=1;m<=12;m++)md+='<option value="'+m+'">'+m+'월</option>';
 var dd='';for(var d=1;d<=31;d++)dd+='<option value="'+d+'">'+d+'일</option>';
 MG.$('yo').innerHTML='<div class="yres fade" style="background:'+G[3]+';border:2.5px solid '+G[2]+'"><div class="top"><img src="/img/tg-'+['bag','up','shh'][g]+'.webp" alt=""><div><span style="font-weight:800">'+y+'년생 · '+YD.zn[z]+'띠</span><b class="g" style="color:'+G[2]+'">'+G[0]+'</b><small>'+G[1]+'</small></div></div>'
  +'<p style="margin:12px 0 8px">'+YD.rel[z]+'</p>'+(sam?'<p style="margin:0 0 8px"><b>2027년은 삼재 마지막 해(날삼재)예요.</b></p>':'')
  +'<div class="mdo" style="background:#fff">✅ <b>해볼 일</b> '+YD.do[z][0]+'<br>⚠️ <b>조심할 일</b> '+YD.do[z][1]+'</div></div>'
  +'<div class="yres" style="background:#fff8e9;border:2px solid #f5dca6"><b style="font-size:1.1rem">그런데 '+y+'년생이 모두 같지는 않아요</b><p style="margin:6px 0 10px">좋은 달은 태어난 날에 따라 달라요. 생일만 고르면 '+y+'년생 중 내 달력을 바로 보여 드려요.</p><div class="mdsel"><select id="ym" aria-label="태어난 달"><option value="">태어난 달</option>'+md+'</select><select id="yd" aria-label="태어난 날"><option value="">태어난 날</option>'+dd+'</select></div><button class="btn gold w" style="margin-top:10px" onclick="goCal()">내 2027년 달력 보기 (무료)</button><p class="note center" style="margin:8px 0 0">양력 생일 기준 · 입력한 생일은 이 기기에만 저장돼요<br>음력 생일만 안다면 <a href="/lunar-converter">양력으로 바꾸기</a></p></div>'
  +'<div class="row" style="margin-top:12px"><button class="btn ghost" style="flex:1" onclick="shareY()">같은 '+(y%100<10?'0':'')+(y%100)+'년생 친구에게 보내기</button></div>'
  +(MG.dSeol()>0?MG.seolCard('year','tile t-yel seolt'):'')+'<a class="tile t-yel" style="display:'+(MG.dSeol()>0?'none':'flex')+';align-items:center;gap:10px;margin-top:12px;text-align:left" href="/family" onclick="MG.ev(\'mg_year_fam\')"><img src="/img/tg-read.webp" alt="" style="width:64px;height:auto"><span><b>우리 가족은 다 어떤 해일까?</b><small>부모님·배우자·아이까지 한 장으로 보기</small></span></a>';
 history.replaceState(null,'','/year?y='+y);
 if(go){MG.ev('mg_year_pick',{g:g,d:Math.floor(y/10)*10});setTimeout(function(){MG.$('yo').scrollIntoView({behavior:'smooth',block:'start'});},60);}}
function goCal(){var m=+MG.$('ym').value,d=+MG.$('yd').value;if(!m||!d){MG.$(m?'yd':'ym').focus();return;}var x=new Date(Date.UTC(Y,m-1,d));if(x.getUTCMonth()!==m-1){alert(Y+'년 '+m+'월에는 '+d+'일이 없어요. 날짜를 다시 골라 주세요.');return;}
 var p=function(n){return(n<10?'0':'')+n;};MG.rememberBirth(Y+'-'+p(m)+'-'+p(d),false);MG.ev('mg_year_go');location.href='/2027';}
function shareY(){MG.ev('mg_year_share');var z=(Y-4)%12;MG.share(Y+'년생 2027년은?',Y+'년생('+YD.zn[z]+'띠) 2027년은 '+YD.gn[YD.g[z]][0]+'래. 너도 태어난 해 눌러 봐',location.origin+'/year?y='+Y);}
document.addEventListener('DOMContentLoaded',function(){var q=+new URLSearchParams(location.search).get('y'),b=MG.parse(MG.load('mg-birth')),y=q>=1940&&q<=2020?q:0;dec(y?Math.floor(Math.min(y,2019)/10)*10:b&&b[0]>=1940&&b[0]<2021?Math.floor(Math.min(b[0],2019)/10)*10:1970);if(y)pick(y);});
</script>'''
    return page('/year', '2027 띠별 운세 — 출생연도로 보는 합·충·삼재 | 운세보는 호랭이', '2027 띠별 운세를 출생연도로 바로 확인. 태어난 해만 누르면 양의 해와 합이 드는지, 무난한지, 속도를 조절할 해인지 바로 확인. 1946~2020년생 출생연도표와 삼재띠, 생일로 보는 월별 달력까지.', '2027 띠별 운세', body, js, faq, [('출생연도별 2027', '/year')], og_title='2027년 내 출생연도는 합? 무난? 속도 조절?', kw='2027 출생연도별 운세,2027 띠별 운세,2027년 띠 궁합,2027 삼재띠', og_img='/img/og/year.jpg')


def pages():
    return {'year.html': year_page()}
