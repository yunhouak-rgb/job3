import json, os
from common import *
from p_main import IMG

DATA = open(os.path.join(os.path.dirname(__file__), 'tojeong_data.json'), encoding='utf-8').read()


def tojeong():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-bag','hero-img','토정비결 호랭이')}<p style="color:var(--sub);margin:0">생년월일만 넣으면 144괘 중 내 2027년 괘를 전통 작괘법으로 뽑아 드려요</p></div>
<section class="card"><label class="f" for="tb">생년월일</label><input class="in" type="date" id="tb" min="1920-01-01" max="2026-12-31">
<div class="seg" style="margin-top:10px"><label><input type="radio" name="cal" value="s" checked> 양력</label><label><input type="radio" name="cal" value="l"> 음력</label><label><input type="checkbox" id="leap"> 윤달</label></div>
<div style="margin-top:14px"><button class="btn w" onclick="run()">2027 토정비결 보기 📜</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">토정비결 괘는 이렇게 뽑아요</h2>
<p>토정비결은 세는나이와 <b>음력</b> 생월·생일로 상괘(1~8)·중괘(1~6)·하괘(1~3) 세 숫자를 만들어 144괘 중 하나를 찾는 신년 운세예요.</p>
<ul><li><b>상괘</b> = (2027년 세는나이 + 2027년 태세수) ÷ 8의 나머지</li><li><b>중괘</b> = (2027년 내 생월의 날수 30 또는 29 + 그 달의 월건수) ÷ 6의 나머지</li><li><b>하괘</b> = (음력 생일 + 2027년 그날의 일진수) ÷ 3의 나머지</li></ul>
<p>나머지가 0이면 각각 8·6·3으로 봐요. 2027년(정미년)의 태세수는 19예요. 양력으로 넣으면 한국천문연구원 기준 음력으로 바꿔서 계산해요.</p>
<p class="note">괘마다 전해 오는 첫 구절과 운세보는 호랭이의 쉬운 풀이를 보여 드려요. 판본마다 구절이 조금씩 달라요. 재미로 참고해 주세요.</p></section>'''
    faq = [('2027 토정비결은 무료인가요?', '네. 생년월일만 넣으면 2027년 괘 번호와 첫 구절 풀이를 무료로 볼 수 있어요.'),
           ('토정비결은 양력으로 보나요, 음력으로 보나요?', '음력으로 봐요. 양력 생일을 넣으면 음력으로 바꿔서 계산해요.'),
           ('윤달에 태어났으면 어떻게 하나요?', '윤달 생일은 같은 숫자의 평달로 보고 계산해요.'),
           ('생일이 음력 30일인데 2027년 그 달이 29일까지면요?', '운세보는 호랭이는 그 달 마지막 날(29일)의 일진을 써서 하괘를 계산해요.')]
    js = r'''<script>
var TJ=%DATA%;
var SEN_S=[9,8,7,6,5,9,8,7,6,5],SEN_B=[9,8,7,6,5,4,9,8,7,6,5,4],MID_B=[9,11,8,8,11,7,7,11,10,10,11,9];
var Y27={st:TJ.L[108][0],lens:[]};(function(){var b=TJ.L[108][2];for(var i=0;i<12;i++)Y27.lens.push(b>>i&1?30:29);})();
function toLunar(y,m,d){var n=Math.round(Date.UTC(y,m-1,d)/86400000),i;for(i=TJ.L.length-1;i>=0;i--)if(TJ.L[i][0]<=n)break;
 var r=TJ.L[i],off=n-r[0],seq=[];for(var k=1;k<=12;k++){seq.push([k,0]);if(k===r[1])seq.push([k,1]);}
 for(var j=0;j<seq.length;j++){var L=(r[2]>>j&1)?30:29;if(off<L)return{y:1919+i,m:seq[j][0],d:off+1,leap:seq[j][1]};off-=L;}return null;}
function calc(ly,lm,ld){var age=2027-ly+1,tae=19,up=(age+tae)%8||8;
 var L=Y27.lens[lm-1],ms=(8+lm-1)%10,mb=(2+lm-1)%12,wol=SEN_S[ms]+SEN_B[mb],mid=(L+wol)%6||6;
 var dd=Math.min(ld,L),off=0;for(var i=0;i<lm-1;i++)off+=Y27.lens[i];var n=Y27.st+off+dd-1,di=((54+n-10957)%60+60)%60;
 var il=SEN_S[di%10]+MID_B[di%12],lo=(ld+il)%3||3;
 return{g:''+up+mid+lo,age:age,tae:tae,L:L,wol:wol,il:il,day:MG.S[di%10]+MG.B[di%12],mon:MG.S[ms]+MG.B[mb],up:up,mid:mid,lo:lo};}
var TONE=[null,['☀️','맑음','good'],['⛅','구름 조금','soso'],['☔','우산 챙기기','warn']];
function run(){var p=MG.parse(MG.$('tb').value);if(!p){alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(MG.$('tb').value,false);
 var sol=(document.querySelector('input[name=cal]:checked')||{}).value!=='l',lu=sol?toLunar(p[0],p[1],p[2]):{y:p[0],m:p[1],d:p[2],leap:MG.$('leap').checked};
 if(!lu||lu.d>30){alert('날짜를 다시 확인해 주세요');return;}
 var r=calc(lu.y,lu.m,lu.d),G=TJ.G[r.g],t=TONE[G[2]];window._r=r;
 var h='<div class="card fade"><div class="big">'+MG.img('tg-bag','res-img')+'<small>2027 정미년 나의 토정비결</small><b>'+r.g+'괘</b><small><span class="tag '+t[2]+'">'+t[0]+' '+t[1]+'</span></small></div>'
 +(G[0]?'<p class="center" style="font-family:Jua;font-size:1.35rem;margin:14px 0 4px">“'+G[0]+'”</p><p class="center">'+G[1]+'</p>':'<p class="center">이 괘의 첫 구절은 판본마다 달라 싣지 않았어요.</p>')
 +'<details style="margin-top:10px"><summary>계산 과정 보기</summary><p class="note">음력 '+lu.y+'년 '+lu.m+'월 '+lu.d+'일'+(lu.leap?'(윤달→평달로 계산)':'')+' · 2027년 세는나이 '+r.age+'세<br>상괘 ('+r.age+'+태세수 '+r.tae+') ÷ 8 → '+r.up+'<br>중괘 (2027년 음력 '+lu.m+'월 '+r.L+'일 + 월건수 '+r.wol+' ['+r.mon+']) ÷ 6 → '+r.mid+'<br>하괘 ('+lu.d+' + 일진수 '+r.il+' ['+r.day+'일]) ÷ 3 → '+r.lo+'</p></details>'
 +'<div class="row" style="margin-top:12px"><button class="btn share" style="flex:1" onclick="card()">📸 결과 카드</button><button class="btn ghost" style="flex:1" onclick="sh()">링크 보내기</button></div></div>';
 h+=MG.unlocked('ny27')?'<div class="card"><h3>📅 월별 흐름은?</h3><p>토정비결은 한 해의 큰 그림이에요. 달마다 흐름은 신년운세 리포트에서 확인하세요.</p><a class="btn w" href="/2027">내 2027 월별 운세 보기 →</a></div>'
 :MG.payBox('ny27',{kicker:'✦ 토정비결 다음 단계',title:'달마다 언제 움직이고 언제 쉴지',items:['📅 1~12월 직장·재물·연애·대인운 별점과 풀이','🧭 운이 좋은 달·지출 조심할 달·말조심할 달 요약','📈 한 해 중 가장 힘이 실리는 분기'],cta:'2027 월별 운세 전체 보기'});
 MG.$('out').innerHTML=h+MG.crossSell('ny27');MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_tojeong',{g:r.g});}
function card(){var r=window._r,G=TJ.G[r.g];MG.shareCard({img:'/img/tg-bag.webp',kicker:'2027 토정비결',title:r.g+'괘',sub:G[0]||'',lines:G[1]?[G[1].split('. ')[0]]:[],path:'/tojeong'},'내 2027 토정비결 '+r.g+'괘 나왔어','https://unse.jobok.co.kr/tojeong?from=share');}
function sh(){MG.share('2027 토정비결','내 2027 토정비결 '+window._r.g+'괘 나왔어! 너도 봐',location.origin+'/tojeong?from=share');}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();MG.fillBirth('tb');});
</script>'''.replace('%DATA%', DATA)
    return page('/tojeong', '2027 토정비결 무료 — 정미년 토정비결 괘 풀이 (생년월일) | 운세보는 호랭이', '2027 정미년 토정비결을 무료로. 생년월일을 넣으면 음력으로 바꿔 전통 작괘법(상괘·중괘·하괘)으로 144괘 중 내 괘와 첫 구절 풀이를 보여 드려요.', '2027 토정비결 📜', body, js, faq, [('2027 토정비결', '/tojeong')], og_title='2027 토정비결, 내 괘는 몇 번? 📜', kw='토정비결,2027 토정비결,토정비결 무료,토정비결 2027 무료,정미년 토정비결')


def pages():
    return {'tojeong.html': tojeong()}
