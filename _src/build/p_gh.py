from common import *
from p_main import BIRTH, IMG


def gunghap():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('p-gh','hero-img','궁합 토끼와 곰')}</div>
<section class="card"><h3 class="mt0">💗 나</h3>{BIRTH.format(id='ga')}<h3 style="margin-top:16px">💙 상대</h3>{BIRTH.format(id='gb')}
<div style="margin-top:14px"><button class="btn w" onclick="run(true)">궁합 점수 보기 💞</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">생년월일 궁합은 무엇을 보나요?</h2>
<p>운세보는 호랭이 궁합은 세 가지를 봐요. ① 두 사람 <b>일간의 오행</b>이 서로 살려 주는지(상생), 같은지(비화), 누르는지(상극) ② 두 사람 <b>일지</b>의 합·충·원진 ③ <b>띠</b>의 합·충·원진이에요. 이 세 가지를 더해 100점 만점 점수로 보여 드려요.</p>
<table class="t"><tr><th>관계</th><th>뜻</th><th>예</th></tr>
<tr><td>육합</td><td>둘이 짝을 이루는 사이</td><td>쥐–소, 호랑이–돼지, 토끼–개, 용–닭, 뱀–원숭이, 말–양</td></tr>
<tr><td>삼합</td><td>세 띠가 한 팀이 되는 사이(4살 차이)</td><td>원숭이·쥐·용 / 돼지·토끼·양 / 호랑이·말·개 / 뱀·닭·소</td></tr>
<tr><td>충</td><td>정반대에서 부딪히는 사이(6살 차이)</td><td>쥐–말, 소–양, 호랑이–원숭이 등</td></tr>
<tr><td>원진</td><td>괜히 서운함이 쌓이기 쉬운 사이</td><td>쥐–양, 소–말, 호랑이–닭, 토끼–원숭이, 용–돼지, 뱀–개</td></tr></table>
<h2>천간합이란?</h2><p>두 사람의 일간이 갑–기, 을–경, 병–신, 정–임, 무–계처럼 짝을 이루면 ‘천간합’이라고 해서 서로 강하게 끌리는 사이로 봐요. 상세 궁합 리포트에서 함께 짚어 드려요.</p>
<p>궁합 점수가 낮다고 나쁜 인연이라는 뜻은 아니에요. 부딪히는 지점을 미리 알면 오히려 더 잘 맞춰 갈 수 있어요.</p></section>'''
    faq = [('무료 궁합은 어디까지 볼 수 있나요?', '궁합 점수, 두 사람의 기본 관계(오행), 일지·띠 궁합 풀이는 무료예요. 끌림의 이유, 싸울 때 패턴과 화해법, 2027년 두 사람의 월별 흐름은 상세 리포트에서 볼 수 있어요.'),
           ('4살 차이 궁합이 좋다는 말은 왜 나오나요?', '4살 차이는 같은 삼합 그룹에 속하는 경우가 많아서예요. 예를 들어 원숭이·쥐·용띠는 4살씩 차이 나요.'),
           ('6살 차이는 궁합이 나쁜가요?', '6살 차이는 띠로 정반대인 ‘충’이 돼서 부딪히기 쉽다고 봐요. 하지만 일간 오행이 상생이면 서로 자극이 되는 사이로도 풀어요.')]
    js = r'''<script>
var RT={same:'같은 글자라 비슷한 생각을 해요. 편하지만 둘 다 고집이 생기면 누구도 안 물러서요.',liuhe:'서로 끌어당기는 짝꿍 자리예요. 말하지 않아도 통하는 순간이 많아요.',sanhe:'한 팀처럼 같은 방향을 보는 사이예요. 함께 무언가를 이루기 좋아요.',chung:'정반대 성향이라 처음엔 강하게 끌리고, 생활에서는 부딪히기 쉬워요. 거리 조절이 핵심이에요.',wonjin:'이유 없이 서운함이 쌓이기 쉬운 사이예요. 서운한 건 그날 바로 말하는 게 좋아요.',none:'특별히 부딪히거나 묶이는 관계가 없어 무난해요. 오행 궁합이 더 크게 작용해요.'};
var RN={same:'같은 글자',liuhe:'육합',sanhe:'삼합',chung:'충',wonjin:'원진',none:'무난'},RS={same:4,liuhe:12,sanhe:10,chung:-10,wonjin:-7,none:2};
var FIGHT=['서운하면 곧게 따지고 들어요. 자존심을 건드리면 오래가요.','불같이 터지고 금방 풀려요. 그 자리에서 말이 세질 수 있어요.','참고 참다 한 번에 닫아 버려요. 침묵이 길어져요.','옳고 그름을 따져 이기려 해요. 말이 칼처럼 날카로워져요.','말없이 피하거나 거리를 둬요. 연락이 뚝 끊기듯 조용해져요.'];
var CALM=['먼저 “네 말이 맞아” 하고 인정해 주는 한마디','잠깐 열을 식힌 뒤 밝은 얼굴로 다시 말 걸기','재촉하지 말고 기다려 주기, 좋아하는 간식 같은 작은 챙김','감정보다 사실을 차분히 정리해서 말하기','혼자 있을 시간을 준 뒤 다정한 메시지 하나'];
var LONG={saeng:['주는 쪽이 지치지 않게 고마움을 말로 표현하기','받는 쪽도 먼저 챙기는 날을 따로 만들기','기념일·여행은 둘이 함께 계획하기'],bihwa:['누가 정하고 누가 챙길지 역할 나누기','경쟁 대신 같이 이룰 목표 하나 정하기','각자의 시간과 취미 존중하기'],geuk:['중요한 결정은 번갈아 가며 하기','이기는 대화 대신 묻는 대화로 바꾸기','서운한 건 그날 바로, 짧게 말하기']};
var TV={jeonggwan:1,jeongjae:1,siksin:1,jeongin:.5,pyeonjae:.5,bigyeon:0,pyeonin:-.5,sanggwan:-.5,pyeongwan:-.5,geopjae:-1},BV={liuhe:1,sanhe:.5,chung:-1,wonjin:-.5,same:0,none:0};
function elrel(a,b){if(a===b)return['bihwa','비화(같은 오행)',8,'같은 결의 사람이라 편한 친구 같은 사이예요. 경쟁하지 않도록 역할을 나누면 좋아요.'];
 if((a+1)%5===b)return['saeng','상생(내가 살려 줌)',14,'내가 상대를 챙기고 키워 주는 사이예요. 상대는 나에게 편안함을 느껴요.'];
 if((b+1)%5===a)return['saeng','상생(상대가 살려 줌)',14,'상대가 나를 챙기고 키워 주는 사이예요. 나는 상대 곁에서 힘이 나요.'];
 if((a+2)%5===b)return['geuk','상극(내가 이끎)',0,'내가 이끌고 상대가 맞춰 주는 구도가 되기 쉬워요. 상대의 속도를 존중해 주세요.'];
 return['geuk','상극(상대가 이끎)',0,'상대가 리드하는 구도가 되기 쉬워요. 내 마음을 분명히 말해야 오래가요.'];}
function bd(id){var v=MG.$(id).value,p=MG.parse(v);if(!p)return null;var i=MG.dayIdx(p[0],p[1],p[2],MG.$(id+'Late').checked);return{st:i%10,br:i%12,zb:MG.zodiac(p[0],p[1],p[2])};}
function monthScore(P,m){return TV[MG.ten(P.st,m[1])]+BV[MG.brRel(P.br,m[2])];}
function run(scroll){var A=bd('ga'),B=bd('gb');if(!A||!B){if(scroll)alert('두 사람의 생년월일을 모두 넣어 주세요');return;}
 MG.rememberBirth(MG.$('ga').value,MG.$('gaLate').checked);MG.save('mg-gb',MG.$('gb').value);
 var e=elrel(MG.el(A.st),MG.el(B.st)),d=MG.brRel(A.br,B.br),z=MG.brRel(A.zb,B.zb),hap=((A.st-B.st+10)%10)===5;
 var s=Math.max(52,Math.min(98,62+e[2]+RS[d]+Math.round(RS[z]/2)+(hap?4:0)));
 var mood=s>=88?['💖','찰떡궁합']:s>=78?['💗','잘 맞는 사이']:s>=66?['💛','맞춰 가면 좋은 사이']:['🧡','노력형 궁합'];
 var nmA=MG.ilju(A.st,A.br),nmB=MG.ilju(B.st,B.br);
 var ms=MG.M27.map(function(m){return[m,(monthScore(A,m)+monthScore(B,m))/2];});
 var good=ms.slice().sort(function(x,y){return y[1]-x[1];}).filter(function(x){return x[1]>0;}).slice(0,3),bad=ms.slice().sort(function(x,y){return x[1]-y[1];}).filter(function(x){return x[1]<0;}).slice(0,2);
 var h='<div class="card fade"><div class="big"><div class="row" style="justify-content:center;gap:0">'+MG.img('z'+A.br,'','').replace('class=""','style="width:96px;height:96px"')+'<span style="font-size:1.8rem;align-self:center">'+mood[0]+'</span>'+MG.img('z'+B.br,'','').replace('class=""','style="width:96px;height:96px"')+'</div><small>'+nmA+' × '+nmB+'</small><b>'+s+'점 · '+mood[1]+'</b><div class="bar" style="max-width:280px;margin:8px auto"><i style="width:'+s+'%"></i></div></div>'
 +'<h3 style="margin-top:16px">🌿 기본 궁합 — '+e[1]+'</h3><p>'+MG.DM[A.st].e+' '+MG.DM[A.st].n+' × '+MG.DM[B.st].e+' '+MG.DM[B.st].n+'. '+e[3]+'</p>'
 +'<h3>🏠 속마음 궁합(일지) — '+RN[d]+'</h3><p>'+RT[d]+'</p>'
 +'<h3>'+MG.ANI[A.zb][0]+MG.ANI[B.zb][0]+' 띠 궁합 — '+MG.ANI[A.zb][1]+'띠 × '+MG.ANI[B.zb][1]+'띠 · '+RN[z]+'</h3><p>'+RT[z]+'</p>'
 +'<div class="row" style="margin-top:12px"><button class="btn" style="flex:1" onclick="invite()">💌 다른 사람과도 궁합 보기 (링크 보내기)</button><button class="btn share" style="flex:1" onclick="card()">📸 결과 카드</button></div>'+(window._invited?'<button class="btn gold w" style="margin-top:8px" onclick="reply()">💌 초대한 친구에게 결과 알려 주기</button>':'')+'</div>';
 if(MG.unlocked('gh')){
  h+='<div class="card fade"><h3>💘 서로에게 끌리는 진짜 이유</h3><p>'+(hap?'두 사람 일간이 <b>천간합('+MG.S[A.st]+'·'+MG.S[B.st]+')</b>이에요. 처음 만났을 때부터 묘하게 끌리는, 자석 같은 사이로 봐요. ':'')+(e[0]==='saeng'?'한쪽이 다른 쪽을 자연스럽게 채워 줘서, 곁에 있으면 편안해지는 끌림이에요.':e[0]==='bihwa'?'말이 잘 통하고 생각이 비슷해서, 친구처럼 시작해 연인이 되기 쉬운 끌림이에요.':'나와 다른 점이 신기하고 자극이 되는 끌림이에요. 서로에게 없는 걸 가진 사이예요.')+'</p>'
   +'<h3>⚡ 싸울 때 각자의 패턴</h3><p><b>나('+MG.DM[A.st].n+')</b> — '+FIGHT[MG.el(A.st)]+'<br><b>상대('+MG.DM[B.st].n+')</b> — '+FIGHT[MG.el(B.st)]+'</p>'
   +'<h3>🕊️ 화해하는 법</h3><p><b>상대를 풀어 주려면:</b> '+CALM[MG.el(B.st)]+'<br><b>상대가 나를 풀어 주려면:</b> '+CALM[MG.el(A.st)]+'</p>'
   +'<h3>📅 2027년 두 사람의 흐름</h3>'+ms.map(function(x){var v=x[1],t=v>=1?['good','함께 좋은 달']:v<=-0.75?['warn','다툼 주의']:['soso','무난'];return '<div class="mrow"><span class="m">'+x[0][0]+'월</span><span>'+MG.S[x[0][1]]+MG.B[x[0][2]]+'월</span><span class="tag '+t[0]+'">'+t[1]+'</span></div>';}).join('')
   +'<p><b>여행·기념일 잡기 좋은 달:</b> '+(good.map(function(x){return x[0][0]+'월';}).join(', ')||'뚜렷한 달 없음')+'<br><b>말조심·다툼 주의 달:</b> '+(bad.map(function(x){return x[0][0]+'월';}).join(', ')||'없음')+'</p>'
   +'<h3>🌱 오래가려면 지킬 3가지</h3><ol style="padding-left:20px;margin:0">'+LONG[e[0]].map(function(t){return '<li>'+t+'</li>';}).join('')+'</ol>'
   +(d==='chung'||d==='wonjin'?'<p class="note" style="margin-top:8px">일지가 '+RN[d]+'이라 생활 습관(연락·정리·돈 쓰는 방식) 차이에서 다툼이 시작되기 쉬워요. 미리 규칙을 정해 두세요.</p>':'')+'</div>'+MG.crossSell('gh');
  MG.unsticky();
 }else{
  h+='<div class="card"><h3>🔒 '+nmA+' × '+nmB+' 상세 궁합</h3><div class="teaser"><div><b>'+good.length+'</b><small>2027 함께 좋은 달</small></div><div><b>'+bad.length+'</b><small>다툼 주의 달</small></div><div><b>'+(hap?'있음':'—')+'</b><small>천간합(강한 끌림)</small></div></div>'
   +['💘 서로에게 끌리는 진짜 이유','⚡ 싸울 때 각자의 패턴','🕊️ 화해하는 법 (상대 맞춤)','📅 2027년 두 사람의 월별 흐름','🌱 오래가려면 지킬 3가지'].map(function(t){return '<div class="lock"><span>'+t+'</span><span>🔒</span></div>';}).join('')+'</div>'
   +MG.payBox('gh',{kicker:'✦ 두 사람 전용',title:nmA+' × '+nmB+' 상세 궁합 열기',items:['💘 끌림의 이유와 천간합 여부','⚡ 싸울 때 패턴 · 🕊️ 맞춤 화해법','📅 2027년 함께 좋은 달·다툼 주의 달','🔁 같은 기기에서 다른 사람과도 다시 보기'],cta:'상세 궁합 열기'});
  MG.sticky('💞 '+s+'점의 이유, 상세 궁합 보기');MG.ev('mg_gh_paywall');
 }
 window._pair=nmA+' × '+nmB;MG.$('out').innerHTML=h;if(scroll)MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_gh',{score:s});window._s=s;}
function invite(){var v=MG.$('ga').value;var code=btoa(v.split('-').reverse().join('.')).replace(/=/g,'');MG.share('나랑 궁합 볼래? 💞','내 생일은 넣어 뒀어! 네 생일만 넣으면 우리 궁합 점수가 나와 💞',location.origin+'/gunghap?i='+code);MG.ev('mg_gh_invite');}
function card(){var s=window._s;MG.shareCard({img:'/img/p-gh.webp',kicker:'생년월일 궁합',title:s+'점',sub:window._pair||'',lines:['우리 궁합 점수 '+s+'점!','너희도 해 봐 💞'],path:'/gunghap'},'우리 궁합 '+s+'점 나왔어! 너희도 해봐 💞','https://unse.jobok.co.kr/gunghap?from=share');}
function enc(v){return btoa(v.split('-').reverse().join('.')).replace(/=/g,'');}
function reply(){MG.share('우리 궁합 '+window._s+'점!','네가 보낸 궁합 링크로 봤어 — 우리 궁합 '+window._s+'점 💞 눌러서 확인해 봐',location.origin+'/gunghap?i='+enc(MG.$('gb').value)+'&j='+enc(MG.$('ga').value));MG.ev('mg_gh_reply');}
function sh(){MG.share('우리 궁합 '+window._s+'점','우리 궁합 '+window._s+'점 나왔어! 너희도 해봐 💞',location.origin+'/gunghap');MG.ev('mg_share',{page:'gunghap'});}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();var inv=new URLSearchParams(location.search).get('i');
 if(inv){try{var d=atob(inv).split('.').reverse().join('-');if(MG.parse(d)){MG.$('gb').value=d;window._invited=1;var jj=new URLSearchParams(location.search).get('j');if(jj){try{var d2=atob(jj).split('.').reverse().join('-');if(MG.parse(d2)){MG.$('ga').value=d2;window._invited=0;MG.$('out').insertAdjacentHTML('beforebegin','<div class="card center fade" style="background:#fbf0e3"><b>💌 친구가 궁합 결과를 알려 왔어요!</b></div>');run(false);return;}}catch(e){}}MG.$('out').insertAdjacentHTML('beforebegin','<div class="card center fade" style="background:#fbf0e3"><b>💌 친구가 궁합 보자고 링크를 보냈어요!</b><p class="note">친구 생일은 이미 들어가 있어요. 위의 <b>나</b> 칸에 내 생일만 넣으면 끝!</p></div>');MG.ev('mg_gh_invited');MG.fillBirth('ga','gaLate');if(MG.$('ga').value)run(false);return;}}catch(e){}}
 MG.fillBirth('ga','gaLate');var b=MG.load('mg-gb');if(b)MG.$('gb').value=b;if(MG.$('ga').value&&MG.$('gb').value)run(false);});
</script>'''
    return page('/gunghap', '무료 궁합 보기 — 생년월일 사주 궁합 점수 | 운세보는 호랭이', '두 사람의 생년월일로 보는 무료 궁합. 일간 오행 상생·상극, 일지와 띠의 육합·삼합·충·원진까지 점수로 알려 드려요.', '무료 궁합 💞 우리 몇 점?', body, js, faq, [('궁합', '/gunghap')], og_title='우리 궁합 몇 점일까? 💞', kw='무료 궁합,궁합 보기,사주 궁합,띠 궁합,생년월일 궁합')
