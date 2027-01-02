from common import *
from p_main import BIRTH, GENDER, IMG


def love():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('p-love','hero-img','연애운 호랭이')}<p style="color:var(--sub);margin:0">2027년, 인연은 언제 올까요? 생년월일로 짚어 드려요</p></div>
<section class="card">{BIRTH.format(id='lb')}{GENDER.format(n='lg')}<div style="margin-top:14px"><button class="btn w" onclick="run(true)">2027 연애·결혼운 보기 💘</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">사주로 연애운·결혼운은 어떻게 보나요?</h2>
<p>전통 명리에서는 배우자·연인을 뜻하는 글자를 성별에 따라 다르게 봐요. <b>여성은 관성(편관·정관)</b>, <b>남성은 재성(편재·정재)</b>이 연인과 배우자를 뜻해요. 2027년의 달 가운데 이 글자가 들어오는 달을 ‘인연 달’로 짚어요.</p>
<p>여기에 <b>도화</b>를 더해요. 도화는 이성에게 눈에 띄는 매력을 뜻하는 글자로, 일지·띠가 신자진이면 유(닭), 인오술이면 묘(토끼), 사유축이면 오(말), 해묘미면 자(쥐)가 도화예요. 이 글자가 들어오는 달은 새로운 만남이 생기기 쉬운 달로 봐요.</p>
<h2>헤어짐·다툼을 조심할 달은?</h2>
<p>내 일지(태어난 날의 지지)와 그달의 지지가 <b>충</b>이면 관계에 변화가 생기기 쉽고, <b>원진</b>이면 사소한 서운함이 쌓이기 쉽다고 봐요. 반대로 <b>육합</b>이 되면 가까운 사이가 깊어지는 달이에요.</p>
<table class="t"><tr><th>보는 것</th><th>뜻</th></tr><tr><td>관성(여)·재성(남)이 들어오는 달</td><td>인연·관계 진전</td></tr><tr><td>도화가 들어오는 달</td><td>새로운 만남·매력 상승</td></tr><tr><td>일지와 육합인 달</td><td>가까운 사이가 깊어짐</td></tr><tr><td>일지와 충·원진인 달</td><td>다툼·이별수 주의</td></tr></table>
<p class="note">일주(생년월일) 기준의 간단한 풀이예요. 태어난 시간과 월주까지 보는 정밀 사주와는 다를 수 있어요.</p></section>'''
    faq = [('연애운은 무료로 어디까지 보나요?', '나의 연애 성향, 도화 여부, 2027년 연애운 총평, 1월 연애운, 그리고 인연 달·고백 타이밍·주의 달이 몇 개인지까지 무료예요.'),
           ('왜 성별을 물어보나요?', '전통 명리에서 연인·배우자를 뜻하는 글자가 여성은 관성, 남성은 재성으로 달라서예요.'),
           ('도화살은 나쁜 건가요?', '도화는 사람의 눈길을 끄는 매력을 뜻해요. 요즘은 인기·호감도로 풀이하는 경우가 많아요.'),
           ('재회운도 볼 수 있나요?', '헤어진 사람과 다시 연락이 닿기 쉬운 흐름은 일지와 육합이 되는 달, 인연 글자가 들어오는 달로 함께 짚어 드려요.')]
    js = r'''<script>
var LT={spouse:'마음에 드는 사람이 나타나거나 관계가 한 걸음 나아가기 좋은 달',siksin:'편안한 매력이 드러나 호감을 얻기 쉬운 달',sanggwan:'표현이 솔직해져 고백엔 좋지만 말실수는 조심할 달',bigyeon:'친구 모임에서 인연이 생기기 쉽지만 경쟁자도 보이는 달',geopjae:'질투·경쟁이 생기기 쉬워 감정 소모를 조심할 달',pyeonin:'혼자만의 시간이 필요해 연락이 뜸해지기 쉬운 달',jeongin:'주변 소개나 어른의 도움으로 만남이 생기기 쉬운 달',jae_f:'현실적인 대화(돈·계획)가 관계를 단단하게 하는 달',gwan_m:'책임감이 커지고 진지한 이야기가 오가기 쉬운 달'};
var BRT={liuhe:' 일지와 합이라 가까운 사이가 깊어져요.',sanhe:' 사람 사이가 부드럽게 이어져요.',chung:' 일지와 충이라 다툼·이별수를 조심하세요.',wonjin:' 사소한 서운함이 쌓이기 쉬워요.',same:'',none:''};
function ctx(){var v=MG.$('lb').value,p=MG.parse(v);if(!p)return null;var late=MG.$('lbLate').checked,g=(document.querySelector('input[name=lg]:checked')||{}).value||'f';
 var i=MG.dayIdx(p[0],p[1],p[2],late);return{v:v,late:late,g:g,st:i%10,br:i%12,zb:MG.zodiac(p[0],p[1],p[2])};}
function mon(C,m){var t=MG.ten(C.st,m[1]),sp=C.g==='m'?['pyeonjae','jeongjae']:['pyeongwan','jeonggwan'],s=3,tags=[],txt;
 if(sp.indexOf(t)>=0){s+=1.5;tags.push('인연');txt=LT.spouse;}
 else if(t==='pyeonjae'||t==='jeongjae'){txt=LT.jae_f;}else if(t==='pyeongwan'||t==='jeonggwan'){txt=LT.gwan_m;s-=.5;}
 else{txt=LT[t];if(t==='siksin'||t==='sanggwan')s+=.5;if(t==='geopjae')s-=1;if(t==='bigyeon'||t==='pyeonin')s-=.5;}
 var peach=MG.PEACH(C.br),r=MG.brRel(C.br,m[2]);
 if(m[2]===peach){s+=1;tags.push('도화');txt+=' · 도화가 들어와 이성 눈에 띄기 쉬워요.';}
 if(r==='liuhe'){s+=1;tags.push('합');}if(r==='sanhe')s+=.5;if(r==='chung'){s-=1.5;tags.push('충');}if(r==='wonjin'){s-=1;tags.push('원진');}
 txt+=BRT[r];return{m:m,t:t,s:Math.max(1,Math.min(5,Math.round(s))),raw:s,tags:tags,txt:txt,r:r};}
function row(x,free){var cls=x.s>=4?'good':x.s<=2?'warn':'soso',lab=x.s>=4?'💘 좋은 달':x.s<=2?'⚠️ 주의':'무난';
 return '<div class="month"><div class="h">2027년 '+x.m[0]+'월 · '+MG.S[x.m[1]]+MG.B[x.m[2]]+'월'+(free?' <span class="badge mint">무료</span>':'')+' <span class="tag '+cls+'">'+lab+'</span></div><b>연애운 <span style="color:#c4472f">'+MG.stars(x.s)+'</span>'+(x.tags.length?' · '+x.tags.join('·'):'')+'</b><div style="font-size:.9rem">'+x.txt+'</div></div>';}
function run(scroll){var C=ctx();if(!C){if(scroll)alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(C.v,C.late);MG.save('mg-g',C.g);
 var dm=MG.DM[C.st],nm=MG.ilju(C.st,C.br),peach=MG.PEACH(C.br),peachY=MG.PEACH(C.zb),dohwa=(peach===C.zb)||(peachY===C.br);
 var rows=MG.M27.map(function(m){return mon(C,m);}),yt=MG.ten(C.st,3),sp=C.g==='m'?['pyeonjae','jeongjae']:['pyeongwan','jeonggwan'],yr=MG.brRel(C.br,7);
 var yTxt=sp.indexOf(yt)>=0?'2027년은 연인·배우자를 뜻하는 기운('+(C.g==='m'?'재성':'관성')+')이 한 해 내내 들어오는 해예요. 인연 운이 강한 해로 봐요.'
  :(yt==='siksin'||yt==='sanggwan')?'2027년은 매력과 표현이 살아나는 해예요. 먼저 다가가는 쪽이 유리하고, 호감을 얻기 쉬운 해로 봐요.'
  :(yt==='jeongin'||yt==='pyeonin')?'2027년은 마음이 안으로 향하는 해예요. 소개나 오래 알던 사람과의 편안한 인연이 더 잘 맞는 해로 봐요.'
  :(yt==='bigyeon'||yt==='geopjae')?'2027년은 친구·동료가 많아지는 해예요. 모임에서 인연이 생기기 쉽지만 경쟁자도 함께 보이는 해로 봐요.'
  :'2027년은 연애보다 현실(일·돈·책임)에 마음이 가기 쉬운 해예요. 조건과 미래를 함께 이야기할 수 있는 사람이 눈에 들어와요.';
 yTxt+=yr==='liuhe'?' 내 일지와 2027년(미)이 합이라 가까운 사람과 정이 깊어지는 흐름도 있어요.':yr==='chung'?' 내 일지와 2027년(미)이 충이라 이사·이직처럼 생활이 바뀌며 관계에도 변화가 오기 쉬워요.':yr==='wonjin'?' 내 일지와 2027년(미)이 원진이라 서운함은 쌓아 두지 않는 게 좋아요.':'';
 var inyeon=rows.filter(function(x){return x.tags.indexOf('인연')>=0||x.tags.indexOf('도화')>=0;}),best=rows.slice().sort(function(a,b){return b.raw-a.raw;}).slice(0,2),warn=rows.filter(function(x){return x.s<=2;});
 var h='<div class="card fade"><div class="big">'+MG.img('z'+C.br,'res-img')+'<small>나의 일주</small><b>'+nm+' · '+MG.animal(C.st,C.br)+'</b><div class="chips"><span class="chip">도화 '+(dohwa?'있음 🌸':'없음')+'</span><span class="chip">'+(C.g==='m'?'남성':'여성')+' · '+(C.g==='m'?'재성':'관성')+'이 인연 글자</span></div></div>'
 +'<h3 style="margin-top:16px">💗 나의 연애 성향</h3><p>'+dm.love+' '+MG.BR[C.br]+'</p>'
 +'<h3>🌸 도화(매력) — '+(dohwa?'있어요':'뚜렷하지 않아요')+'</h3><p>'+(dohwa?'일지·띠 기준으로 도화가 있어요. 사람들의 눈길을 끄는 매력이 있고, 첫인상에서 호감을 얻기 쉬운 편이에요.':'일지·띠 기준으로는 도화가 뚜렷하지 않아요. 첫눈에 반하는 인연보다 알아 갈수록 깊어지는 인연이 잘 맞아요. 도화는 해마다 들어오는 달이 있어요.')+'</p>'
 +'<h3>📅 2027 연애운 총평</h3><p>'+yTxt+'</p>'+row(rows[0],true)+'</div>';
 if(MG.unlocked('love27')){
  var mar=rows.filter(function(x){return x.tags.indexOf('인연')>=0&&(x.r==='liuhe'||x.r==='sanhe');});if(!mar.length)mar=rows.filter(function(x){return x.tags.indexOf('인연')>=0;}).slice(0,2);
  var e=MG.el(C.st),pe=C.g==='m'?(e+2)%5:(e+3)%5,lh=MG.LIUHE.filter(function(x){return x.indexOf(C.zb)>=0;})[0],lz=lh[0]===C.zb?lh[1]:lh[0],sg=MG.SANHE.filter(function(g){return g.indexOf(C.zb)>=0;})[0].filter(function(x){return x!==C.zb;});
  h+='<div class="card fade"><h3>💘 2027년 월별 연애운 (1~12월)</h3>'+rows.map(function(x){return row(x);}).join('')+'</div>'
   +'<div class="card"><h3>🧭 2027 연애 타이밍 요약</h3><ul style="padding-left:18px;margin:0;line-height:1.9">'
   +'<li><b>인연이 들어오는 달:</b> '+(inyeon.map(function(x){return x.m[0]+'월';}).join(', ')||'뚜렷한 달 없음 — 지금 관계에 집중')+'</li>'
   +'<li><b>고백·데이트 신청 타이밍:</b> '+best.map(function(x){return x.m[0]+'월';}).join(', ')+'</li>'
   +'<li><b>다툼·이별수 주의 달:</b> '+(warn.map(function(x){return x.m[0]+'월';}).join(', ')||'없음')+'</li>'
   +'<li><b>결혼 이야기가 진전되기 쉬운 달:</b> '+(mar.map(function(x){return x.m[0]+'월';}).join(', ')||'2027년엔 뚜렷하지 않음 — 관계를 다지는 해')+'</li>'
   +'<li><b>재회 연락이 닿기 쉬운 달:</b> '+(rows.filter(function(x){return x.r==='liuhe'||(x.tags.indexOf('인연')>=0&&x.r!=='chung');}).slice(0,3).map(function(x){return x.m[0]+'월';}).join(', ')||'뚜렷한 달 없음')+'</li></ul></div>'
   +'<div class="card"><h3>🔑 나와 잘 맞는 상대</h3><p><b>일간:</b> '+MG.S[pe*2]+MG.EL[pe]+'·'+MG.S[pe*2+1]+MG.EL[pe]+' ('+MG.EL[pe]+' 기운의 사람) — '+(C.g==='m'?'내가 아끼고 챙기고 싶어지는':'나를 이끌고 든든하게 해 주는')+' 타입이에요.<br><b>띠:</b> '+MG.ANI[lz][0]+MG.ANI[lz][1]+'띠(육합), '+sg.map(function(x){return MG.ANI[x][0]+MG.ANI[x][1]+'띠';}).join('·')+'(삼합)</p><a class="btn ghost w" href="/gunghap">그 사람과 궁합 점수 보기 →</a></div>'+MG.crossSell('love27');
  MG.unsticky();
 }else{
  h+='<div class="card"><h3>🔒 '+nm+'의 2027 연애 달력</h3><div class="teaser"><div><b>'+inyeon.length+'</b><small>인연이 오는 달</small></div><div><b>2</b><small>고백 타이밍</small></div><div><b>'+warn.length+'</b><small>이별·다툼 주의</small></div></div>'
   +rows.slice(1).map(function(x){return '<div class="lock"><span>2027년 '+x.m[0]+'월 · 연애운 <span class="blur">'+MG.stars(x.s)+'</span></span><span>🔒</span></div>';}).join('')+'</div>'
   +MG.payBox('love27',{kicker:'✦ '+nm+' 전용',title:'2027 연애·결혼운 전체 열기',items:['💘 2~12월 월별 연애운 별점과 풀이','🧭 인연이 오는 달·고백 타이밍·이별수 주의 달','💍 결혼 이야기가 진전되기 쉬운 달','🔁 재회 연락이 닿기 쉬운 달','🔑 나와 잘 맞는 상대의 일간·띠'],cta:'연애·결혼운 전체 보기'});
  MG.sticky('💘 인연이 오는 달 '+inyeon.length+'개, 언제인지 보기');MG.ev('mg_love_paywall');
 }
 MG.$('out').innerHTML=h;if(scroll)MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_love',{g:C.g,inyeon:inyeon.length});window._n=inyeon.length;}
function sh(){MG.share('2027년 내 인연이 오는 달은?','2027년 인연이 오는 달이 '+window._n+'개래 💘 너도 봐봐',location.origin+'/love');}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();MG.fillBirth('lb','lbLate');var g=MG.load('mg-g');if(g){var el=document.querySelector('input[name=lg][value='+g+']');if(el)el.checked=true;}if(MG.$('lb').value)run(false);});
</script>'''
    return page('/love', '2027 연애운·결혼운 무료 — 생년월일 사주로 보는 인연 오는 달 | 운세보는 호랭이', '생년월일로 무료로 보는 2027년 연애운·결혼운. 나의 도화 여부, 연애 성향, 인연이 들어오는 달과 고백 타이밍, 이별수 주의 달까지 사주로 짚어 드려요.', '2027 연애·결혼운 💘 인연은 언제?', body, js, faq, [('연애·결혼운', '/love')], og_title='2027년, 내 인연이 오는 달은? 💘', kw='연애운,2027 연애운,결혼운 사주,재회운,도화살,연애운 사주 무료')


def shop():
    body = '''<div class="center" style="margin-top:-14px"><img src="/img/tg-bag.webp" class="hero-img" alt="선물상자"></div>
<p class="center" style="color:var(--sub);margin:0">생년월일 하나로 열리는 호랭이 리포트. 가입 없이 결제하고 바로 열어요</p>
<div id="shop"></div>
<section class="card prose"><h2 class="mt0">받는 방법</h2><ol><li>원하는 리포트를 골라 결제해요(가입 필요 없음).</li><li>결제하면 전용 링크(이용 코드)가 바로 전달돼요.</li><li>링크를 열고 생년월일을 넣으면 전체 결과가 열려요. 같은 기기에서는 가족·연인 생일도 넣어 볼 수 있어요.</li></ol>
<p class="note">모든 리포트는 전통 명리를 바탕으로 한 재미 콘텐츠예요. 디지털 콘텐츠 특성상 이용 코드를 확인한 뒤에는 청약철회가 제한될 수 있어요.</p></section>'''
    js = r'''<script>
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();
 var D={ny27:'2027년 1~12월 직장·재물·연애·대인운과 좋은 달·조심할 달 요약',love27:'인연이 오는 달·고백 타이밍·이별수·결혼운·재회운·잘 맞는 상대',gd:'이사·계약·개업·결혼 날짜와 피할 날 달력, 1년 치 PDF',dw:'지나온 10년들과 앞으로 남은 대운, 2036년까지 한 해씩',gh:'끌림의 이유·천간합·싸움 패턴과 화해법·2027 커플 월별 흐름',fam:'6명까지 12개월 가족 달력·가족 사이 관계·부모님께 보내는 선물 링크'};
 var sum=MG.P.ny27.price+MG.P.love27.price+MG.P.gh.price,pk=MG.P.pkg;
 var h='<a class="card shop-card" href="'+(pk.url||'#pk')+'" '+(pk.url?'target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\'pkg\'})" ':'onclick="MG.ev(\'mg_shop_click\',{p:\'pkg\'});MG.reserve(\'pkg\');return false;" ')+'style="background:linear-gradient(160deg,#fbf0e0,#f7e4cb);border:2px solid #e2c48e">'+MG.img('tg-bag','',pk.n)+'<span><b>올인원 3종 패키지 <span class="ribbon">추천</span></b><small>신년운세 + 연애·결혼운 + 궁합 상세를 한 번에. 코드 하나로 세 리포트가 모두 열려요.</small><span class="pr">'+MG.won(pk.price)+'</span> <small style="display:inline;text-decoration:line-through">'+MG.won(sum)+'</small> <small style="display:inline">따로 살 때보다 '+MG.won(sum-pk.price)+' 아껴요</small></span></a><div id="res-pkg"></div>';
 ['ny27','gd','dw','fam','love27','gh'].forEach(function(k){var p=MG.P[k];h+='<a class="card shop-card" href="'+p.page+'" onclick="MG.ev(\'mg_shop_click\',{p:\''+k+'\'})">'+MG.img(p.img,'',p.n)+'<span><b>'+p.n+(MG.unlocked(k)?' <span class="ribbon" style="background:#3fbf9c">열림</span>':'')+'</b><small>'+D[k]+'</small><span class="pr">'+MG.won(p.price)+'</span> <small style="display:inline">· 무료 미리보기 있음</small></span></a>';});
 h+=MG.det('shop');
 h+='<details class="card codebox"><summary>이용 코드 입력하기</summary><div class="row"><input class="in" id="code-shop" placeholder="이용 코드" style="flex:1"><button class="btn" onclick="MG.codeBtn(\'shop\')">열기</button></div><div class="note" id="cmsg-shop"></div></details>';
 MG.$('shop').innerHTML=h;MG.ev('mg_shop_view');});
</script>'''
    faq = [('패키지는 무엇이 다른가요?', '신년운세·연애결혼운·궁합 상세 세 리포트를 코드 하나로 모두 열 수 있어요. 따로 사는 것보다 저렴해요.'),
           ('결제 후 어떻게 보나요?', '결제하면 전용 링크(이용 코드)가 전달되고, 링크를 열면 바로 전체 결과가 열려요.')]
    import json as _j
    _P = [('2027 신년운세 12개월 리포트', 4900, 'LmLXq', '/2027'), ('2027 내 좋은 날 찾기', 9900, '5MhqU', '/good-day'), ('내 인생 대운표', 6900, 'lkcjd', '/daeun'), ('2027 연애·결혼운 리포트', 4900, 'Bi2UF', '/love'), ('궁합 상세 리포트', 4900, 'A5j7S', '/gunghap'), ('2027 가족 신년운세 리포트 (6명까지)', 9900, 'rLWSZ', '/family'), ('사주 맞춤 아기 이름 후보 리포트', 9900, 'BhH_V', '/naming'), ('사주 맞춤 개명 이름 후보 리포트', 9900, 'pN3Zb', '/gaemyeong'), ('사주 맞춤 행운 부적 (고화질)', 2900, 'OLiRk', '/bujeok'), ('올인원 3종 패키지', 9900, 'pzrHX', '/shop'), ('2027 내 운 한 장 요약 카드', 1900, '312Qe', '/2027')]
    body = '<script type="application/ld+json">' + _j.dumps({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Product", "name": n, "brand": {"@type": "Brand", "name": NAME}, "url": SITE + pg, "offers": {"@type": "Offer", "price": str(pr), "priceCurrency": "KRW", "availability": "https://schema.org/InStock", "url": "https://www.latpeed.com/products/" + k}}} for i, (n, pr, k, pg) in enumerate(_P)]}, ensure_ascii=False) + '</script>' + body
    return page('/shop', '호랭이 상점 — 2027 신년운세·연애운·궁합 리포트 | 운세보는 호랭이', '생년월일로 보는 호랭이 리포트 모음. 2027 신년운세 12개월, 연애·결혼운, 궁합 상세 리포트와 3종 패키지.', '호랭이 상점 🎁', body, js, faq, [('호랭이 상점', '/shop')], app=False, kw='신년운세 리포트,연애운 리포트,궁합 리포트')
