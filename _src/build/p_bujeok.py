from common import *
from p_main import BIRTH, IMG

BJ = [
 ('money', '재물 부적', '돈이 술술 들어오는 2027', ['#fff6d8', '#ffe29a'], '#b07a12', 1, '재물운 좋은 달', '재물 부적 배경화면 — 금전운 올리는 귀여운 부적 만들기', '돈 들어오는 재물 부적을 이름과 소원을 넣어 무료로 만들고 폰 배경화면으로 저장하세요.', '재물 부적,금전 부적,재물 부적 배경화면,돈 부적'),
 ('pass', '합격 부적', '합격 소식만 들려라', ['#e8f4ff', '#bfe0ff'], '#3d7cc9', 0, '일·합격운 좋은 달', '합격 부적 배경화면 — 시험·취업 합격 기원 부적 만들기', '수능·자격증·취업 합격을 기원하는 귀여운 합격 부적을 무료로 만들고 배경화면으로 저장하세요.', '합격 부적,합격 부적 배경화면,시험 부적,수능 부적'),
 ('love', '연애 부적', '좋은 인연이 찾아와요', ['#fbf1e2', '#ffc9dc'], '#c4472f', 2, '연애운 좋은 달', '연애 부적 배경화면 — 사랑·인연 부르는 귀여운 부적 만들기', '좋은 인연과 사랑을 부르는 연애 부적을 이름과 소원으로 만들어 배경화면으로 저장하세요.', '연애 부적,사랑 부적,연애운 부적,인연 부적'),
 ('health', '건강 부적', '아프지 말고 튼튼하게', ['#eafaf2', '#bdebd5'], '#2f9a72', -1, '힘이 실리는 달', '건강 부적 배경화면 — 가족 건강 기원 부적 만들기', '나와 가족의 건강을 기원하는 귀여운 건강 부적을 무료로 만들어 선물해 보세요.', '건강 부적,건강 기원 부적,부적 배경화면'),
 ('wish', '소원 부적', '바라는 일이 이루어져요', ['#f3efff', '#d8ccff'], '#33466b', -1, '운이 좋은 달', '소원 부적 만들기 — 소원 성취 행운 부적 배경화면', '이루고 싶은 소원을 적어 나만의 소원 부적을 만들고 배경화면으로 저장하세요.', '소원 부적,소원 성취 부적,행운 부적,행운 부적 배경화면'),
 ('guard', '액막이 부적', '나쁜 일은 비켜 가요', ['#fff0ec', '#ffc8bd'], '#d24a3a', -1, '운이 좋은 달', '액막이 부적 배경화면 — 삼재·나쁜 기운 막는 귀여운 부적', '삼재나 나쁜 기운이 걱정될 때 귀여운 액막이 부적을 만들어 배경화면으로 지녀 보세요.', '액막이 부적,삼재 부적,부적 배경화면,행운 부적'),
]


def _tool(pre):
    cards = ''.join(f'<button class="bj-pick{" on" if k == pre else ""}" data-k="{k}" onclick="pick(\'{k}\')"><img src="/img/bj-{k}.webp" alt="{n}" loading="lazy"><span>{n}</span></button>' for k, n, *_ in BJ)
    return f'''<section class="card"><h2 class="mt0">① 부적 고르기</h2><div class="bj-grid">{cards}</div>
<h2>② 이름과 소원 적기</h2><label class="f" for="bjName">이름 (또는 닉네임)</label><input class="in" id="bjName" maxlength="8" placeholder="예: 호랭이">
<label class="f" for="bjWish">소원 한 줄 <span class="note">(최대 16자)</span></label><input class="in" id="bjWish" maxlength="16">
<details style="margin-top:10px"><summary class="note" style="cursor:pointer">🌙 생년월일을 넣으면 사주 맞춤 부적이 돼요 (선택)</summary>{BIRTH.format(id='bjB')}</details>
<div style="margin-top:14px"><button class="btn w" onclick="draw(true)">내 부적 만들기 ✨</button></div></section>
<div id="bjOut"></div>'''


JS = r'''<script>
var BJ=%BJ%,CUR='%PRE%';
function pick(k){CUR=k;document.querySelectorAll('.bj-pick').forEach(function(b){b.classList.toggle('on',b.dataset.k===k);});var w=MG.$('bjWish');if(!w.dataset.touched)w.value=BJ[k][1];MG.ev('mg_bj_pick',{k:k});}
function ld(src){return new Promise(function(r,j){var i=new Image();i.onload=function(){r(i);};i.onerror=j;i.src=src;});}
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
async function render(hd,info){var t=BJ[CUR],W=hd?1440:720,H=hd?2560:1280,s=W/1080,cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
 try{await document.fonts.load('bold '+(60*s)+'px "Gowun Batang"','행운 부적'+(MG.$('bjWish').value||'')+(MG.$('bjName').value||''));}catch(e){}
 var bg0=t[2][0],bg1=t[2][1];if(hd&&info){bg1=MG.ELC[info.gen]+'66';}
 var g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,bg0);g.addColorStop(1,bg1);c.fillStyle='#fffdf8';c.fillRect(0,0,W,H);c.fillStyle=g;c.fillRect(0,0,W,H);
 c.fillStyle='rgba(255,255,255,.55)';for(var i=0;i<26;i++){var x=(i*397)%W,y=(i*613)%H,r=(6+(i*7)%14)*s;c.beginPath();c.arc(x,y,r,0,7);c.fill();}
 var card=await ld('/img/bj-'+CUR+'.webp'),cw=780*s,ch=cw*card.height/card.width,cx=(W-cw)/2,cy=(H-ch)/2-30*s;
 c.shadowColor='rgba(120,80,100,.25)';c.shadowBlur=40*s;c.shadowOffsetY=16*s;c.drawImage(card,cx,cy,cw,ch);c.shadowColor='transparent';
 c.textAlign='center';c.fillStyle=t[3];var mid=W/2,top=cy+ch*0.315;
 c.font='bold '+(84*s)+'px "Gowun Batang",serif';c.fillText(t[0],mid,top);
 c.font='bold '+(34*s)+'px "Gowun Batang",serif';c.globalAlpha=.75;c.fillText('2027 정미년',mid,top+56*s);c.globalAlpha=1;
 var wish=(MG.$('bjWish').value||t[1]).slice(0,16);c.fillStyle='#2c3142';c.font='bold '+(62*s)+'px "Gowun Batang",serif';
 if(wish.length>8){var sp=-1,best=99;for(var k=0;k<wish.length;k++){if(wish[k]===' '&&Math.abs(k-wish.length/2)<best){best=Math.abs(k-wish.length/2);sp=k;}}
  var l1=sp>0?wish.slice(0,sp):wish.slice(0,Math.ceil(wish.length/2)),l2=sp>0?wish.slice(sp+1):wish.slice(Math.ceil(wish.length/2));c.fillText(l1,mid,top+168*s);c.fillText(l2,mid,top+248*s);}
 else c.fillText(wish,mid,top+200*s);
 var nm=MG.$('bjName').value.trim();if(nm){c.font='bold '+(46*s)+'px "Gowun Batang",serif';c.fillStyle=t[3];c.fillText('— '+nm.slice(0,8)+' —',mid,top+328*s);}
 if(hd&&info){var z=await ld('/img/z'+info.br+'.webp');c.drawImage(z,mid+222*s,top-84*s,112*s,112*s);
  c.font='bold '+(34*s)+'px "Gowun Batang",serif';c.fillStyle='#2c3142';c.fillText(info.nm+' · 행운의 색 '+MG.ELCN[info.gen],mid,top+398*s);
  if(info.months.length){c.fillStyle=t[3];c.fillText(t[5]+' '+info.months.join('·')+'월',mid,top+448*s);}}
 if(!hd){c.font=(28*s)+'px Pretendard, sans-serif';c.fillStyle='rgba(74,59,82,.55)';c.fillText('운세보는 호랭이에서 만들기 · unse.jobok.co.kr',mid,H-70*s);}
 return cv;}
function info(){var v=MG.$('bjBirth')?MG.$('bjB').value:MG.$('bjB').value,p=MG.parse(v);if(!p)return null;var i=MG.dayIdx(p[0],p[1],p[2],MG.$('bjBLate').checked),st=i%10,br=i%12;
 MG.rememberBirth(v,MG.$('bjBLate').checked);return{st:st,br:br,nm:MG.ilju(st,br),gen:(MG.el(st)+4)%5,months:MG.goodMonths(st,BJ[CUR][4])};}
async function draw(scroll){var paid=MG.unlocked('bj'),inf=info(),cv=await render(paid,inf),url=cv.toDataURL('image/png');window._cv=cv;
 var h='<div class="card fade center"><img src="'+url+'" style="width:min(320px,80%);border-radius:18px;box-shadow:0 10px 30px rgba(150,100,130,.25)" alt="내 부적">'
 +'<div class="row" style="margin-top:14px"><button class="btn w" onclick="save()">📲 배경화면으로 저장</button><button class="btn ghost w" onclick="sh()">친구에게 부적 선물하기 🎁</button></div>'
 +(paid?'<p class="note">고화질·사주 맞춤 부적이 열려 있어요.'+(inf?'':' 생년월일을 넣으면 일주 동물과 좋은 달이 들어가요.')+'</p>':'')+'</div>';
 if(!paid){var t=BJ[CUR];h+=MG.payBox('bj',{kicker:'✦ '+(inf?inf.nm+' 전용':'사주 맞춤'),title:'사주 맞춤 행운 부적 열기',items:['🖼️ 고화질(1440×2560) · 하단 문구 없는 깨끗한 배경화면','🐾 내 일주 동물 캐릭터가 부적에 쏙','🎨 내 일간에 맞는 행운의 색으로 배경 변경',(inf?'📅 '+t[5]+' '+(inf.months.join('·')||'—')+'월 표시':'📅 2027년 '+t[5]+' 표시'),'♾️ 6종 부적 모두, 가족 것까지 계속 만들기'],cta:'맞춤 부적 만들기'});}
 MG.$('bjOut').innerHTML=h;if(scroll)MG.$('bjOut').scrollIntoView({behavior:'smooth'});MG.ev('mg_bj_make',{k:CUR,paid:paid?1:0,birth:inf?1:0});}
function save(){var cv=window._cv;MG.ev('mg_bj_save',{k:CUR});cv.toBlob(function(b){var f=new File([b],'horangi-bujeok-'+CUR+'.png',{type:'image/png'});
 if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],title:'내 행운 부적'}).catch(function(){});}
 else{var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;document.body.appendChild(a);a.click();a.remove();}},'image/png');}
function sh(){MG.share('행운 부적 선물 🎁','너한테 '+BJ[CUR][0]+' 하나 만들어 줄게! 여기서 네 이름 넣고 받아 가 ✨',location.origin+'/bujeok-'+CUR+'?gift=1');MG.ev('mg_share',{page:'bujeok',k:CUR});}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();MG.fillBirth('bjB','bjBLate');if(MG.unlocked('bj')){var bd=MG.$('bjB').closest('details');if(bd){bd.open=true;bd.querySelector('summary').textContent='🌙 생년월일을 넣어야 사주 맞춤 부적이 돼요';}}MG.$('bjWish').value=BJ[CUR][1];MG.$('bjWish').addEventListener('input',function(){this.dataset.touched=1;});
 if(new URLSearchParams(location.search).get('gift'))MG.$('bjOut').innerHTML='<div class="card center fade"><b>🎁 친구가 부적을 선물했어요!</b><p class="note">이름만 넣으면 나만의 '+BJ[CUR][0]+'이 완성돼요.</p></div>';});
</script>'''

CSS_NOTE = ''


def _js(pre):
    data = {k: [n, w, c, col, ax, lab] for k, n, w, c, col, ax, lab, *_ in BJ}
    return JS.replace('%BJ%', json.dumps(data, ensure_ascii=False)).replace('%PRE%', pre)


def hub():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-bag','hero-img','부적 든 호랭이')}<p style="color:var(--sub);margin:0">이름과 소원만 넣으면 폰 배경화면용 행운 부적 완성!</p></div>''' + _tool('money') + '''
<section class="card prose"><h2 class="mt0">부적 배경화면, 이렇게 써요</h2>
<p>운세보는 호랭이 부적은 전통 부적 문양 대신 귀여운 캐릭터와 내 소원을 담은 <b>응원 카드</b>예요. 휴대폰 배경화면이나 잠금화면으로 설정해 두고 하루에 한 번씩 소원을 떠올리는 용도로 즐겨 주세요.</p>
<table class="t"><tr><th>부적</th><th>이럴 때</th></tr><tr><td><a href="/bujeok-money">재물 부적</a></td><td>돈 관리·부수입·저축 목표</td></tr><tr><td><a href="/bujeok-pass">합격 부적</a></td><td>수능·자격증·취업·승진 시험</td></tr><tr><td><a href="/bujeok-love">연애 부적</a></td><td>새 인연·짝사랑·연인과의 행복</td></tr><tr><td><a href="/bujeok-health">건강 부적</a></td><td>나와 가족의 건강 기원</td></tr><tr><td><a href="/bujeok-wish">소원 부적</a></td><td>꼭 이루고 싶은 한 가지</td></tr><tr><td><a href="/bujeok-guard">액막이 부적</a></td><td>삼재·걱정되는 일이 있을 때</td></tr></table>
<p>생년월일을 넣으면 내 일간에 맞는 <b>행운의 색</b>과 <b>일주 동물</b>, 2027년 운이 좋은 달까지 담은 사주 맞춤 부적으로 만들 수 있어요.</p>
<p class="note">부적은 재미와 응원을 위한 콘텐츠예요. 효과를 보장하지 않아요.</p></section>'''
    faq = [('부적 만들기는 무료인가요?', '네. 6종 부적을 이름과 소원을 넣어 무료로 만들고 저장할 수 있어요. 고화질·사주 맞춤 부적은 유료예요.'),
           ('배경화면으로 어떻게 저장하나요?', '‘배경화면으로 저장’을 누르면 휴대폰에서는 공유창이 열려요. ‘이미지 저장’을 고른 뒤 사진 앱에서 배경화면으로 설정하세요.'),
           ('친구에게 선물할 수 있나요?', '‘친구에게 부적 선물하기’로 링크를 보내면 친구가 자기 이름을 넣어 바로 받아 갈 수 있어요.')]
    return page('/bujeok', '부적 만들기 — 귀여운 행운 부적 배경화면 무료 (재물·합격·연애) | 운세보는 호랭이', '이름과 소원만 넣으면 귀여운 행운 부적 배경화면 완성. 재물·합격·연애·건강·소원·액막이 6종 부적을 무료로 만들고 저장하세요.', '부적 만들기 🧧 행운 부적 배경화면', body, _js('money'), faq, [('부적 만들기', '/bujeok')], og_title='나만의 행운 부적 만들기 🧧', kw='부적 만들기,부적 만들기 사이트,행운 부적,부적 배경화면,행운 부적 배경화면')


def sub(k):
    b = [x for x in BJ if x[0] == k][0]
    _, n, w, c, col, ax, lab, title, desc, kw = b
    body = f'''<div class="center" style="margin-top:-14px"><img class="hero-img bjh" src="/img/bj-{k}.webp" width="96" height="199" alt="{n}"><p style="color:var(--sub);margin:4px 0 0">{desc}</p></div>''' + _tool(k) + f'''
<section class="card prose"><h2 class="mt0">{n} 배경화면 만드는 법</h2><ol><li>위에서 {n}을 고르고 이름과 소원 한 줄을 적어요. 기본 문구는 ‘{w}’예요.</li><li>‘내 부적 만들기’를 누르면 9:16 폰 배경화면 크기로 완성돼요.</li><li>‘배경화면으로 저장’ 후 사진 앱에서 배경화면·잠금화면으로 설정해요.</li></ol>
<p>생년월일을 넣으면 내 일주 동물과 행운의 색, 2027년 {lab}까지 담은 사주 맞춤 {n}이 돼요. 다른 부적이 필요하면 <a href="/bujeok">부적 만들기 전체</a>에서 골라 보세요.</p>
<p class="note">재미와 응원을 위한 콘텐츠예요. 효과를 보장하지 않아요.</p></section>'''
    faq = [(f'{n}는 무료인가요?', f'네. 이름과 소원을 넣은 {n} 배경화면은 무료로 만들 수 있어요.'), ('사주 맞춤 부적은 무엇이 다른가요?', '고화질에 하단 문구가 없고, 내 일주 동물·행운의 색·2027년 좋은 달이 들어가요.')]
    return page(f'/bujeok-{k}', f'{title} | 운세보는 호랭이', desc if len(desc)>=60 else desc+' 이름과 소원만 넣으면 무료로 저장할 수 있어요.', f'{n} 만들기 ✨', body, _js(k), faq, [('부적 만들기', '/bujeok'), (n, f'/bujeok-{k}')], kw=kw)


def pages():
    out = {'bujeok.html': hub()}
    for x in BJ:
        out[f'bujeok-{x[0]}.html'] = sub(x[0])
    return out
