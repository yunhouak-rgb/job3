from common import *
from p_main import IMG


def _parts():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-up','hero-img','작명 호랭이')}<p style="color:var(--sub);margin:0">아기 사주에 부족한 기운을 채워 주는 이름, 대법원 인명용 한자로 찾아요</p></div>
<section class="card">
<label class="f" for="nb">아기 생년월일 (양력)</label><input class="in" type="date" id="nb" min="1920-01-01" max="2028-12-31">
<label class="f" for="nt">태어난 시간 <span class="note">(모르면 비워 두세요)</span></label><input class="in" type="time" id="nt">
<div class="row" style="margin-top:6px"><div style="flex:1"><label class="f" for="ns">성 (한글)</label><input class="in" id="ns" maxlength="1" placeholder="예: 김" oninput="fillSel('ns','nsh',1)"></div><div style="flex:1.4"><label class="f" for="nsh">성 한자</label><select class="in" id="nsh"></select></div></div>
<div class="seg" style="margin-top:14px"><label><input type="radio" name="mode" value="a" checked onchange="mode()"> 지은 이름 풀이</label><label><input type="radio" name="mode" value="r" onchange="mode()"> 사주 맞춤 이름 찾기</label></div>
<div id="modeR" style="margin-top:10px;display:none"><label class="f">아기 성별</label><div class="seg"><label><input type="radio" name="gd" value="m"> 남아</label><label><input type="radio" name="gd" value="f"> 여아</label><label><input type="radio" name="gd" value="a" checked> 상관없음</label></div></div>
<div id="modeA" style="margin-top:10px"><div class="row"><div style="flex:1"><label class="f" for="n1">이름 첫 글자</label><input class="in" id="n1" maxlength="1" placeholder="예: 서" oninput="fillSel('n1','n1h')"><select class="in" id="n1h" style="margin-top:6px"></select></div><div style="flex:1"><label class="f" for="n2">이름 둘째 글자</label><input class="in" id="n2" maxlength="1" placeholder="예: 윤" oninput="fillSel('n2','n2h')"><select class="in" id="n2h" style="margin-top:6px"></select></div></div></div>
<div style="margin-top:14px"><button class="btn w" id="go" onclick="run()">이름 풀이 보기 ✍️</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">호랭이 작명은 이렇게 봐요</h2>
<ul><li><b>사주 오행</b> — 생년월일(과 시간)로 연·월·일(·시) 기둥을 세우고 목·화·토·금·수가 몇 개인지 세요. 달은 절기(입춘·경칩…)로 나눠요.</li>
<li><b>수리 4격</b> — 한자 획수로 원격(이름 두 글자)·형격(성+첫 글자)·이격(성+끝 글자)·정격(전체)을 만들어 81수 길흉을 봐요. 획수는 성명학에서 쓰는 <b>원획</b>(氵는 水로 4획, 艹는 艸로 6획처럼)으로 세요.</li>
<li><b>발음오행</b> — 성과 이름 첫소리의 오행이 서로 살려 주는지 봐요. ㄱㅋ 목, ㄴㄷㄹㅌ 화, ㅇㅎ 토, ㅅㅈㅊ 금, ㅁㅂㅍ 수로 보는 다수설 기준이에요.</li></ul>
<p><b>호랭이 점수(100점)</b> = 수리 4격 50점(길 12.5점, 자료마다 다른 수 6점) + 발음 흐름 25점(상생 12.5점, 같은 오행 8점) + 사주 보완 25점(이름 첫소리가 사주에 가장 적은 오행이면 25점).</p>
<p class="note">한자 목록은 대법원 전자가족관계등록시스템의 인명용 한자 조회 결과예요. 81수 길흉은 자료마다 다른 수(49·51·58·73·75·77)를 따로 표시했어요. 성명학은 학파마다 기준이 달라요. 재미와 참고용으로 봐 주시고, 출생신고 전에는 대법원 인명용 한자 조회로 한 번 더 확인하세요.</p></section>'''
    faq = [('사주 작명 무료로 볼 수 있나요?', '네. 지은 이름 풀이와 사주 맞춤 이름 후보 3개를 무료로 볼 수 있어요.'),
           ('어떤 한자를 쓸 수 있나요?', '대법원이 정한 인명용 한자만 출생신고에 쓸 수 있어요. 운세보는 호랭이는 대법원 인명용 한자 조회 결과에서 한자를 골라요.'),
           ('태어난 시간을 몰라도 되나요?', '네. 시간이 없으면 연·월·일 세 기둥으로 봐요. 시간을 넣으면 시주까지 함께 봐요.'),
           ('획수는 어떻게 세나요?', '성명학에서 쓰는 원획 기준이에요. 氵(삼수변)는 水로 4획, 扌는 手로 4획, 艹는 艸로 6획, 辶는 7획처럼 본래 글자로 세요.')]
    js = r'''<script src="/assets/naming.js"></script><script>
var SUR_DEF={'김':'金','이':'李','박':'朴','최':'崔','정':'鄭','강':'姜','조':'趙','윤':'尹','장':'張','임':'林','한':'韓','오':'吳','서':'徐','신':'申','권':'權','황':'黃','안':'安','송':'宋','류':'柳','유':'劉','홍':'洪','전':'全','고':'高','문':'文','양':'梁','손':'孫','배':'裵','백':'白','허':'許','남':'南','심':'沈','노':'盧','하':'河','곽':'郭','성':'成','차':'車','주':'朱','우':'禹','구':'具','민':'閔','진':'陳','나':'羅','지':'池','엄':'嚴','채':'蔡','원':'元','천':'千','방':'方','공':'孔','현':'玄','함':'咸','변':'卞','염':'廉','여':'呂','추':'秋','도':'都','소':'蘇','석':'石','선':'宣','설':'薛','마':'馬','길':'吉','연':'延','위':'魏','표':'表','명':'明','기':'奇','반':'潘','왕':'王','금':'琴','옥':'玉','육':'陸','인':'印','맹':'孟','제':'諸','모':'牟','탁':'卓','국':'鞠','어':'魚','은':'殷','편':'片','용':'龍','예':'芮','경':'景','봉':'奉','사':'史','부':'夫','가':'賈','복':'卜','태':'太','목':'睦','형':'邢','계':'桂','피':'皮','두':'杜','감':'甘','음':'陰','빈':'賓','동':'董','온':'溫','호':'扈','범':'范','좌':'左','팽':'彭','승':'承','간':'簡','상':'尙','시':'施','갈':'葛'};
var ALIAS={'이':['이','리'],'임':['임','림'],'유':['유','류'],'류':['류','유'],'노':['노','로'],'나':['나','라'],'양':['양','량'],'여':['여','려'],'염':['염','렴'],'용':['용','룡'],'육':['육','륙']};
function opts(syl,sur){var L=[];(ALIAS[syl]||[syl]).forEach(function(s){(NM.H[s]||[]).forEach(function(x){if(!L.some(function(y){return y[0]===x[0];}))L.push(x);});});if(sur)return L;var G=L.filter(NM.good),rk=function(x){return(x[3]===2?0:x[3]===1?2:4)+(NM.POS.test(x[2])?0:1);};G.sort(function(a,b){return rk(a)-rk(b);});return G.concat(L.filter(function(x){return !NM.good(x);}));}
async function fillSel(i,o,sur){await NM.load();var v=MG.$(i).value.trim(),sel=MG.$(o);sel.innerHTML='';if(!v)return;var L=opts(v,sur).filter(function(x){return x[1]>0;});
 if(!L.length){sel.innerHTML='<option value="">인명용 한자 없음</option>';return;}if(!sur)sel.innerHTML='<option value="">한자를 골라 주세요</option>';
 L.slice(0,sur?400:120).forEach(function(x){var op=document.createElement('option');op.value=x[0]+'|'+x[1];op.textContent=x[0]+' '+(x[2]||'')+' ('+x[1]+'획)';sel.appendChild(op);});
 if(sur&&SUR_DEF[v]){for(var k=0;k<sel.options.length;k++)if(sel.options[k].value.indexOf(SUR_DEF[v]+'|')===0){sel.selectedIndex=k;break;}}}
function mode(){var r=(document.querySelector('input[name=mode]:checked')||{}).value==='r';MG.$('modeA').style.display=r?'none':'';MG.$('modeR').style.display=r?'':'none';MG.$('go').textContent=r?'사주 맞춤 이름 찾기 🔎':'이름 풀이 보기 ✍️';}
function sajuHtml(S,c){var lab=['연주','월주','일주','시주'];
 var cols=S.P.map(function(p,i){return '<div style="flex:1;text-align:center;background:#fff7fb;border-radius:12px;padding:8px 2px"><small class="note">'+lab[i]+'</small><div style="font-family:Jua;font-size:1.5rem;line-height:1.3">'+MG.HS[p[0]]+'<br>'+MG.HB[p[1]]+'</div></div>';}).join('');
 var mx=Math.max.apply(null,c)||1,bars=c.map(function(v,i){return '<div class="row" style="align-items:center;gap:8px;margin:4px 0"><b style="width:44px">'+NM.ELH[i]+' '+NM.EL[i]+'</b><div style="flex:1;background:#f3eef6;border-radius:8px;height:14px"><i style="display:block;height:14px;border-radius:8px;width:'+(v/mx*100)+'%;background:'+MG.ELC[i]+'"></i></div><span style="width:20px">'+v+'</span></div>';}).join('');
 var w=NM.weak(c);return '<div class="card fade"><h3 class="mt0">👶 아기 사주</h3><div class="row" style="gap:6px">'+cols+'</div>'+(S.edge?'<p class="note">절기가 바뀌는 시각과 아주 가까워요. 태어난 시간을 넣으면 더 정확해요.</p>':'')+'<h3>🌈 오행 분포</h3>'+bars+'<p>사주에 가장 적은 기운: <b>'+w.map(function(i){return NM.ELH[i]+'('+NM.EL[i]+')';}).join(', ')+'</b> — 이름으로 채워 주면 좋은 기운이에요.</p></div>';}
function base(){var p=MG.parse(MG.$('nb').value);if(!p){alert('아기 생년월일을 넣어 주세요');return null;}var t=MG.$('nt').value,tm=t?(+t.split(':')[0])*60+(+t.split(':')[1]):null;
 var sur=MG.$('ns').value.trim(),sh=MG.$('nsh').value;if(!sur||!sh){alert('성과 성 한자를 골라 주세요');return null;}
 var S=NM.pillars(p[0],p[1],p[2],tm),c=NM.count(S.P);return{S:S,c:c,w:NM.weak(c),sur:sur,sh:[sh.split('|')[0],+sh.split('|')[1]]};}
var TAG={g:['길','good'],m:['자료마다 다름','soso'],b:['흉','warn']};
async function run(){await NM.load();var B=base();if(!B)return;var r=(document.querySelector('input[name=mode]:checked')||{}).value==='r';var h=sajuHtml(B.S,B.c);
 if(!r){var a=MG.$('n1').value.trim(),b=MG.$('n2').value.trim(),ah=MG.$('n1h').value,bh=MG.$('n2h').value;if(!a||!b||!ah||!bh){alert('이름 두 글자와 한자를 골라 주세요');return;}
  var A=[ah.split('|')[0],+ah.split('|')[1]],Bb=[bh.split('|')[0],+bh.split('|')[1]],sc=NM.score({s:B.sh[1],a:A[1],b:Bb[1],sur:B.sur,n1:a,n2:b,weak:B.w}),g=sc.g;
  var rows=[['원격','이름 두 글자',g.won,'어린 시절'],['형격','성 + 첫 글자',g.hyeong,'청년기'],['이격','성 + 끝 글자',g.i,'중년기'],['정격','전체',g.jeong,'평생·말년']].map(function(x){var t=TAG[NM.suri(x[2])];return '<tr><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td><td><span class="tag '+t[1]+'">'+t[0]+'</span></td><td class="note">'+x[3]+'</td></tr>';}).join('');
  var e=sc.e,f1=NM.rel(e[0],e[1]),f2=NM.rel(e[1],e[2]);
  h+='<div class="card fade"><div class="big"><small>'+B.sur+a+b+' ('+B.sh[0]+A[0]+Bb[0]+')</small><b>호랭이 점수 '+sc.total+'점</b><div class="bar" style="max-width:280px;margin:8px auto"><i style="width:'+sc.total+'%"></i></div><small>수리 '+sc.parts.suri+' · 발음 흐름 '+sc.parts.flow+' · 사주 보완 '+sc.parts.bal+'</small></div>'
  +'<h3>🔢 수리 4격 (원획)</h3><p class="note">'+B.sh[0]+' '+B.sh[1]+'획 · '+A[0]+' '+A[1]+'획 · '+Bb[0]+' '+Bb[1]+'획</p><div style="overflow-x:auto"><table class="t"><tr><th>격</th><th>계산</th><th>수</th><th>길흉</th><th>시기</th></tr>'+rows+'</table></div>'
  +'<h3>🗣️ 발음오행</h3><p>'+B.sur+'('+NM.EL[e[0]]+') → '+a+'('+NM.EL[e[1]]+') → '+b+'('+NM.EL[e[2]]+') · '+f1[0]+', '+f2[0]+'</p>'
  +'<h3>🌱 사주 보완</h3><p>'+(sc.parts.bal===25?'이름 첫소리에 아기 사주에 부족한 기운이 들어 있어요.':'이름 첫소리가 사주에 부족한 기운('+B.w.map(function(i){return NM.EL[i];}).join('·')+')과는 거리가 있어요. 아래에서 사주 맞춤 이름을 찾아보세요.')+'</p>'
  +'<button class="btn w" onclick="document.querySelector(\'input[name=mode][value=r]\').click();run()">사주 맞춤 이름 후보 보기 🔎</button></div>';
  MG.ev('mg_name_check',{s:sc.total});}
 else{var gd=(document.querySelector('input[name=gd]:checked')||{}).value||'a',L=NM.recommend(B.sur,B.sh,B.w,30,gd),un=MG.unlocked('nm');
  if(!L.length){h+='<div class="card"><p>조건에 맞는 후보를 찾지 못했어요. 성 한자를 바꿔 보세요.</p></div>';}
  else{var card=function(x,i){return '<div class="mrow"><b>'+(i+1)+'. '+B.sur+x.ko+'</b> <span class="note">('+B.sh[0]+x.h[0][0]+x.h[1][0]+')</span> <span class="tag good">'+x.sc.total+'점</span>'+(x.pop?' <span class="tag soso">요즘 인기 이름</span>':'')+'<br><span class="note">'+x.h[0][0]+' '+x.h[0][2]+' · '+x.h[1][0]+' '+x.h[1][2]+' · 4격 모두 길수 · 발음 '+NM.EL[x.sc.e[0]]+'→'+NM.EL[x.sc.e[1]]+'→'+NM.EL[x.sc.e[2]]+'</span>'+(x.alt&&x.alt.length?'<br><span class="note">같은 조건의 다른 한자: '+x.alt.map(function(z){return z[0][0]+z[1][0]+'('+z[0][2].split(' ')[0]+'·'+z[1][2].split(' ')[0]+')';}).join(', ')+'</span>':'')+'</div>';};
   h+='<div class="card fade"><h3 class="mt0">✨ 사주 맞춤 이름 후보</h3><p class="note">부족한 기운('+B.w.map(function(i){return NM.EL[i];}).join('·')+')을 살리고, 수리 4격이 모두 길수인 조합이에요. <b>요즘 인기 이름</b>은 최근 대법원 출생신고 상위 이름 목록에 오른 이름이에요. 총 '+L.length+'개를 찾았어요.</p>'+L.slice(0,un?L.length:3).map(card).join('')+'</div>';
   if(!un)h+=MG.payBox('nm',{kicker:'✦ 우리 아기 전용',title:'나머지 이름 후보 '+(L.length-3)+'개 전체 보기',items:['✍️ 사주 맞춤 이름 후보 최대 30개 (한글·한자·뜻)','🔢 후보마다 수리 4격 길수 확인 완료','🗣️ 성과 이어지는 발음오행 흐름 표시','📋 출생신고 전 대법원 인명용 한자 재확인 안내'],cta:'이름 후보 전체 보기'});}
  MG.ev('mg_name_rec',{n:L.length});}
 MG.$('out').innerHTML=h;MG.$('out').scrollIntoView({behavior:'smooth'});}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();if(MG.unlocked('nm')||MG.unlocked('gm')){var mr=document.querySelector('input[name=mode][value=r]');if(mr){mr.checked=true;mode();}}});
</script>'''
    return body, faq, js


def naming():
    body, faq, js = _parts()
    body += '<p class="center note">어른 이름을 바꾸려면 → <a href="/gaemyeong">개명 이름 추천</a></p>'
    return page('/naming', '사주 작명 무료 — 아기 이름 풀이 점수·사주 맞춤 이름 | 운세보는 호랭이', '무료 사주 작명. 아기 생년월일로 사주에 부족한 오행을 찾고, 대법원 인명용 한자와 원획 수리 4격·발음오행으로 이름 풀이 점수와 사주 맞춤 이름 후보를 보여 드려요.', '사주 작명 ✍️ 아기 이름', body, js, faq, [('사주 작명', '/naming')], og_title='우리 아기 사주에 맞는 이름은? ✍️', kw='사주 작명,사주 작명 무료,아기 이름 작명,이름 풀이,이름 풀이 무료,작명 사이트')


def gaemyeong():
    body, faq, js = _parts()
    R = [("아기 사주에 부족한 기운을 채워 주는 이름, 대법원 인명용 한자로 찾아요", "지금 이름이 내 사주와 맞는지 진단하고, 사주에 부족한 기운을 채우는 개명 이름 후보를 찾아요"),
         ("아기 생년월일", "생년월일"), ("아기 성별", "성별"), ("> 남아<", "> 남자<"), ("> 여아<", "> 여자<"),
         ("지은 이름 풀이", "지금 이름 진단"), ("사주 맞춤 이름 찾기", "개명 이름 찾기"), ("이름 풀이 보기 ✍️", "지금 이름 진단 ✍️"),
         ("👶 아기 사주", "🔮 내 사주"), ("'nm'", "'gm'"), ("✦ 우리 아기 전용", "✦ 내 개명 후보"),
         ("나머지 이름 후보 ", "나머지 개명 후보 "), ("이름 후보 전체 보기", "개명 후보 전체 보기"),
         ("📋 출생신고 전 대법원 인명용 한자 재확인 안내", "📋 개명 신청 전 대법원 인명용 한자 재확인 안내"),
         ("최근 대법원 출생신고 상위 이름 목록에 오른 이름", "최근 대법원 출생신고 상위 이름 목록에 오른 요즘 이름"),
         ("mg_name_rec", "mg_gm_rec"), ("작명 호랭이", "개명 호랭이")]
    for a, b in R:
        assert a in body + js, a
        body = body.replace(a, b); js = js.replace(a, b)
    js = js.replace("alert('생년월일을 넣어 주세요')", "alert('생년월일을 넣어 주세요')")
    body = body.replace('</section>\n<div id="out"></div>', '</section>\n<div id="out"></div>', 1)
    extra = """<section class="card prose"><h2 class="mt0">개명 이름, 이렇게 골라요</h2>
<ol><li><b>지금 이름 진단</b> — 지금 이름의 한자를 넣으면 수리 4격·발음 흐름·사주 보완을 100점으로 봐요.</li>
<li><b>개명 이름 찾기</b> — 사주에 적은 오행을 살리고 수리 4격이 모두 길수인 이름을 찾아요. 요즘 많이 쓰는 이름을 먼저 보여 드려요.</li>
<li><b>한자 고르기</b> — 후보마다 같은 조건을 만족하는 다른 한자 조합도 함께 보여 드려요.</li></ol>
<p class="note">개명은 가정법원(가족관계등록 관서)에 허가를 신청하는 절차예요. 신청 방법과 필요 서류는 대법원 전자가족관계등록시스템에서 확인해 주세요.</p></section>"""
    body = body + extra + '<p class="center note">아기 이름을 찾는다면 → <a href="/naming">사주 작명</a></p>'
    faq = [('개명 이름 추천 무료로 볼 수 있나요?', '네. 지금 이름 진단과 사주 맞춤 개명 후보 3개를 무료로 볼 수 있어요.'),
           ('개명할 때 쓸 수 있는 한자는요?', '대법원이 정한 인명용 한자만 쓸 수 있어요. 운세보는 호랭이는 대법원 인명용 한자 조회 결과에서 한자를 골라요.'),
           ('태어난 시간을 몰라도 되나요?', '네. 시간이 없으면 연·월·일 세 기둥으로 봐요. 시간을 넣으면 시주까지 함께 봐요.'),
           ('획수는 어떻게 세나요?', '성명학에서 쓰는 원획 기준이에요. 氵(삼수변)는 水로 4획, 扌는 手로 4획, 艹는 艸로 6획처럼 본래 글자로 세요.')]
    return page('/gaemyeong', '개명 이름 추천 무료 — 사주 개명 작명·지금 이름 진단 | 운세보는 호랭이', '무료 개명 이름 추천. 생년월일로 사주에 부족한 오행을 찾고, 지금 이름을 수리 4격·발음오행으로 진단한 뒤 대법원 인명용 한자로 사주 맞춤 개명 이름 후보를 보여 드려요.', '개명 이름 추천 ✍️ 사주 개명', body, js, faq, [('개명 이름 추천', '/gaemyeong')], og_title='내 사주에 맞는 새 이름은? ✍️', kw='개명 이름 추천,개명 이름,사주 개명,개명 작명,이름 풀이 무료,개명 이름 짓기')


def pages():
    return {'naming.html': naming(), 'gaemyeong.html': gaemyeong()}
