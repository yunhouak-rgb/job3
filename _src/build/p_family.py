from common import *


def family():
    body = '''<style>
.fm{display:grid;grid-template-columns:86px 1fr 34px;gap:6px;align-items:center;margin-top:8px}.fm input{font:inherit;font-size:1.05rem;padding:12px 10px;border:2px solid var(--line);border-radius:14px;width:100%;min-width:0;background:#fff;color:var(--ink)}.fm input.bad{border-color:#e8654f}.fm button{border:0;background:none;font-size:1.2rem;color:var(--sub);cursor:pointer;padding:8px 0}
.fq{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.fq button{border:1.5px dashed #e6c9a8;background:#fffaf2;border-radius:999px;padding:9px 13px;font:inherit;font-size:.92rem;font-weight:700;color:var(--ink);cursor:pointer}
.fw{overflow-x:auto;margin:10px -4px 0}.fgrid{border-collapse:separate;border-spacing:3px;width:100%;font-size:.86rem;text-align:center}.fgrid th{font-weight:800;padding:5px 3px;white-space:nowrap}.fgrid td{border-radius:10px;padding:8px 2px;font-weight:800;white-space:nowrap;min-width:46px}.fgrid td small{display:block;font-weight:600;font-size:.68rem;opacity:.85}
.f3{background:#ffd9a8;color:#7a3d00}.f2{background:#f4f1ea;color:#5d5648}.f1{background:#d9e2f7;color:#2c3f70}.fx{background:#f3eef5;color:#b7a9bd}
.prs{border:1.5px solid #f0ddd0;border-radius:18px;padding:12px;margin-top:10px;background:#fff}
.cmp td:first-child{white-space:normal}.cmp td,.cmp th{text-align:center}.cmp td:first-child,.cmp th:first-child{text-align:left}
</style>
<div class="center"><img class="hero-img" src="/img/tg-read.webp" width="180" height="176" alt="두루마리를 읽는 호랑이"></div>
<p class="center" style="color:var(--sub);margin:4px 0 0">가족 생일을 넣으면 누구에게 언제 힘이 실리는지<br>한 장으로 모아 드려요</p>
<p class="center" style="margin:8px 0 0"><span class="seolb">🧧 설 선물로 부모님께 보내기 좋아요 <b class="dseol" hidden></b></span></p>
<section class="card" id="fi"><h2 class="mt0" style="font-size:1.15rem">우리 가족 생일 (양력, 6명까지)</h2><div id="fl"></div><div class="fq" id="fq"></div>
<button class="btn gold w" style="margin-top:14px" onclick="run(true)">우리 가족 2027년 보기 (무료)</button>
<p class="note center" style="margin:10px 0 0">가입 없음 · 생일은 이 기기에만 저장돼요 · <a href="#" onclick="demo();return false">예시 가족으로 먼저 보기</a></p></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">가족 운세표는 어떻게 읽나요?</h2><p>각자 태어난 날의 글자(일간)와 2027년 매달의 글자를 견줘 직장·재물·연애·대인 별점을 매기고, 그 합으로 달의 세기를 나눠요. 합이 16점 이상이면 <b>힘이 실리는 달</b>, 10점 이하면 <b>쉬어 갈 달</b>로 표시해요.</p><p>가족 가운데 누가 힘든 달인지 미리 알면 그달에는 먼저 안부를 묻거나 집안일을 나눌 수 있어요. 미래를 맞히는 표가 아니라 서로 챙기는 핑계로 쓰는 표예요.</p>
<h2>4,900원 리포트와 무엇이 다른가요?</h2><table class="t cmp"><tr><th>내용</th><th>개인 4,900원</th><th>가족 9,900원</th></tr><tr><td>한 사람 12개월 풀이</td><td>○</td><td>○</td></tr><tr><td>같은 기기에서 가족 생일 넣어 보기</td><td>○</td><td>○</td></tr><tr><td>가족 전원 12개월을 표 하나로</td><td>—</td><td>○</td></tr><tr><td>가족끼리 관계 풀이</td><td>—</td><td>○</td></tr><tr><td>부모님 폰에서 바로 열리는 선물 링크</td><td>—</td><td>○</td></tr><tr><td>가족 달력 이미지 저장</td><td>—</td><td>○</td></tr></table><p>한 사람 운세만 필요하면 <a href="/2027">개인 신년운세</a>로 충분해요.</p></section>'''
    faq = [('몇 명까지 볼 수 있나요?', '한 번에 6명까지 넣을 수 있어요. 구매한 기기에서는 생일을 바꿔 가며 다시 볼 수 있어요.'),
           ('부모님은 스마트폰이 서툰데 어떻게 보여 드리나요?', '가족 리포트를 열면 가족마다 선물 링크가 나와요. 카카오톡으로 보내면 코드 입력 없이 그분의 12개월 운세가 바로 열려요.'),
           ('음력 생일만 알아요.', '<a href="/lunar-converter">음력 양력 변환기</a>에서 양력으로 바꾼 날짜를 넣어 주세요.'),
           ('생일 정보는 어디에 저장되나요?', '이 기기 브라우저에만 저장되고 서버로 보내지 않아요. 선물 링크에는 받는 분의 호칭과 생일이 주소 안에 들어 있으니 그분에게만 보내 주세요.')]
    js = r'''<script>
var F=[],DEMO=false,NMS=['나','배우자','엄마','아빠','아들','딸','시어머니','장모님','할머니','할아버지','형제','자매'];
var T10={jeonggwan:['인정','공식적인 일이 풀리고 신뢰가 쌓이는 때'],pyeongwan:['바쁨','일이 몰리고 지치기 쉬운 때'],jeongjae:['실속','돈 관리와 저축이 잘 되는 때'],pyeonjae:['기회','사람과 제안이 많이 오가는 때'],siksin:['여유','마음이 편하고 결과가 보이는 때'],sanggwan:['표현','말에 힘이 실리지만 부딪히기도 쉬운 때'],jeongin:['도움','도움과 문서 일이 따르는 때'],pyeonin:['생각','혼자 있고 싶고 생각이 많은 때'],bigyeon:['함께','친구·동료와 어울릴 일이 많은 때'],geopjae:['지출','돈이 새고 경쟁이 세지기 쉬운 때']};
var CARE={pyeongwan:'집안일을 하나 덜어 주세요',pyeonin:'재촉하지 말고 혼자 있을 시간을 주세요',geopjae:'큰돈 쓰는 결정은 같이 의논해 주세요'};
var KT={geopjae:['경쟁','친구와 비교하거나 다투기 쉬운 때'],pyeongwan:['바쁨','할 일이 몰려 지치기 쉬운 때'],jeongjae:['실속','용돈과 습관을 잡기 좋은 때'],jeonggwan:['인정','칭찬받을 일이 생기고 자신감이 붙는 때'],jeongin:['도움','배우는 일에 힘이 붙는 때'],pyeonjae:['기회','새로운 활동과 만남이 많은 때']};
var KC={pyeongwan:'일정을 하나 덜어 주세요',pyeonin:'재촉하지 말고 기다려 주세요',geopjae:'속상한 이야기를 먼저 들어 주세요'};
function tx(p,t){return p.kid&&KT[t]||T10[t];}
function care(p,t){return p.kid?KC[t]:CARE[t];}
/* 일간 오행끼리의 관계 한 줄 */
function elp(a,b){var x=MG.el(a.st),y=MG.el(b.st),A=esc(a.n),Bn=esc(b.n),E=MG.EL;if(x===y)return '타고난 기운이 둘 다 '+E[x]+'(이)라 기질이 닮았어요.';if((x+1)%5===y)return A+'('+E[x]+')의 기운이 '+Bn+'('+E[y]+')을 살려 주는 흐름이에요. 챙기는 쪽은 '+A+', 힘을 얻는 쪽은 '+Bn+'로 봐요.';if((y+1)%5===x)return Bn+'('+E[y]+')의 기운이 '+A+'('+E[x]+')을 살려 주는 흐름이에요. 챙기는 쪽은 '+Bn+', 힘을 얻는 쪽은 '+A+'로 봐요.';if((x+2)%5===y)return A+'('+E[x]+')이 '+Bn+'('+E[y]+')을 다잡는 흐름이에요. '+A+'의 조언이 잔소리로 들리지 않게 한 번만 말해 주세요.';return Bn+'('+E[y]+')이 '+A+'('+E[x]+')을 다잡는 흐름이에요. '+Bn+'의 조언이 잔소리로 들리지 않게 한 번만 말해 주세요.';}
var PR={same:['닮은꼴','생각하는 방식이 비슷해서 말이 잘 통해요. 고집도 닮아서 둘 다 물러서지 않을 때가 있어요.','서로 한 번씩 번갈아 양보하기'],liuhe:['짝이 맞는 사이','짝을 이루는 육합 관계로 봐요. 옆에 있으면 마음이 놓이고 일이 부드럽게 풀리는 조합이에요.','집안 큰일은 이 둘이 맡기'],sanhe:['한 팀','삼합으로 묶이는 사이예요. 같은 목표가 생기면 손발이 잘 맞는 조합으로 봐요.','함께하는 취미나 저축 목표 하나 만들기'],chung:['속도가 다른 사이','정반대 자리의 충 관계예요. 미워서가 아니라 속도와 순서가 달라 부딪히는 조합으로 봐요.','결론을 바로 내지 말고 하루 두고 다시 말하기'],wonjin:['서운함이 쌓이기 쉬운 사이','원진 관계로 봐요. 사소한 말이 오래 남기 쉬운 만큼 표현이 중요한 조합이에요.','고맙다는 말을 문자로라도 자주 하기'],none:['무난한 사이','뚜렷한 합이나 충이 없어요. 서로의 영역을 지켜 주면 편안하게 가는 조합이에요.','한 달에 한 번 같이 밥 먹기']};
var ZG=[2,2,1,0,1,1,0,1,1,1,2,0],GN=['합이 드는 해','무난한 해','속도 조절하는 해'],GC=['#d23b3b','#26804f','#6b46a8'];
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return'&#'+c.charCodeAt(0)+';';});}
function dig(s){return String(s||'').replace(/\D/g,'').slice(0,8);}
function fmt(s){return s.slice(0,4)+(s.length>4?'.'+s.slice(4,6):'')+(s.length>6?'.'+s.slice(6):'');}
function iso(s){if(s.length!==8)return'';var y=+s.slice(0,4),m=+s.slice(4,6),d=+s.slice(6),x=new Date(Date.UTC(y,m-1,d));return y<1920||y>2026||x.getUTCMonth()!==m-1||x.getUTCDate()!==d?'':s.slice(0,4)+'-'+s.slice(4,6)+'-'+s.slice(6);}
function row(i){var m=F[i];return '<div class="fm"><input value="'+esc(m.n)+'" maxlength="6" aria-label="호칭" oninput="F['+i+'].n=this.value"><input id="fb'+i+'" inputmode="numeric" maxlength="10" placeholder="예) 19580315" aria-label="'+esc(m.n)+' 생년월일 8자리" value="'+fmt(m.b)+'" oninput="inp('+i+',this)" onblur="six('+i+',this)"><button type="button" aria-label="'+esc(m.n)+' 지우기" onclick="F.splice('+i+',1);draw()">✕</button></div>';}
function inp(i,t){var s=dig(t.value);t.value=fmt(s);F[i].b=s;t.classList.toggle('bad',s.length===8&&!iso(s));}
function six(i,t){var s=dig(t.value);if(s.length===6){s=(+s.slice(0,2)>26?'19':'20')+s;if(iso(s)){F[i].b=s;t.value=fmt(s);t.classList.remove('bad');}}}
function draw(){MG.$('fl').innerHTML=F.map(function(m,i){return row(i);}).join('');
 var u=F.map(function(m){return m.n;});MG.$('fq').innerHTML=F.length>=6?'<span class="note">6명을 모두 채웠어요</span>':NMS.filter(function(n){return u.indexOf(n)<0;}).slice(0,8).map(function(n){return '<button type="button" onclick="add(\''+n+'\')">+ '+n+'</button>';}).join('');}
function add(n){F.push({n:n,b:''});draw();var e=MG.$('fb'+(F.length-1));e&&e.focus();}
function info(m){var v=iso(m.b),p=MG.parse(v),x=MG.dayIdx(p[0],p[1],p[2],false),st=x%10,br=x%12;return {n:m.n.trim()||'가족',v:v,y:p[0],st:st,br:br,z:MG.zodiac(p[0],p[1],p[2]),kid:2027-p[0]<19,m:MG.M27.map(function(r){var t=MG.ten(st,r[1]);return {t:t,s:MG.TGS[t].reduce(function(a,b){return a+b;},0)};})};}
function lv(s){return s>=16?3:s<=10?1:2;}
var LB=['','쉬어 감','보통','힘 실림'];
function grid(P,n){var h='<div class="fw"><table class="fgrid"><tr><th></th>'+P.map(function(p){return '<th>'+esc(p.n)+'</th>';}).join('')+'</tr>';
 for(var i=0;i<12;i++){h+='<tr><th>'+(i+1)+'월</th>'+P.map(function(p){if(i>=n)return '<td class="fx">🔒</td>';var c=p.m[i],l=lv(c.s);return '<td class="f'+l+'">'+tx(p,c.t)[0]+'<small>'+LB[l]+'</small></td>';}).join('')+'</tr>';}return h+'</table></div>';}
function top1(P,i,mx){var a=P.slice().sort(function(x,y){return mx?y.m[i].s-x.m[i].s:x.m[i].s-y.m[i].s;})[0];return a;}
function monthly(P,n){var h='';for(var i=0;i<n;i++){var a=top1(P,i,1),b=top1(P,i,0),ta=a.m[i],tb=b.m[i];h+='<div class="month"><div class="h">2027년 '+(i+1)+'월</div>'+(ta.s>=14?'<div>👑 <b style="display:inline">이달의 주인공</b> '+esc(a.n)+' — '+tx(a,ta.t)[1]+'</div>':'<div>👑 눈에 띄게 힘이 실리는 사람은 없어요. 다 같이 쉬어 가는 달</div>')+(tb.s<=10?'<div style="margin-top:4px">🤝 <b style="display:inline">챙겨 줄 사람</b> '+esc(b.n)+' — '+tx(b,tb.t)[1]+'. '+care(b,tb.t)+'</div>':'<div style="margin-top:4px">🤝 크게 지치는 사람이 없는 달이에요</div>')+'</div>';}return h;}
function pairs(P){var r=[];for(var i=0;i<P.length;i++)for(var j=i+1;j<P.length;j++)r.push([P[i],P[j],MG.brRel(P[i].br,P[j].br)]);return r;}
function pairH(x){var t=PR[x[2]];return '<div class="prs"><b>'+esc(x[0].n)+' × '+esc(x[1].n)+' — '+t[0]+'</b><p style="margin:4px 0">'+t[1]+' '+elp(x[0],x[1])+'</p><small>💡 '+t[2]+'</small></div>';}
function best(P){return MG.M27.map(function(r,i){return [i+1,P.reduce(function(a,p){return a+p.m[i].s;},0)/P.length,Math.min.apply(null,P.map(function(p){return p.m[i].s;})),P.filter(function(p){return p.m[i].t==='geopjae'&&!p.kid;}).map(function(p){return p.n;})];});}
function mons(p,f){var r=p.m.map(function(c,i){return f(c)?(i+1)+'월':'';}).filter(Boolean);return r.join(', ')||'없음';}
async function link(p){var j=JSON.stringify({n:p.n,b:p.v}),b=btoa(String.fromCharCode.apply(null,new TextEncoder().encode(j))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');return location.origin+'/2027#g='+b+'.'+(await MG.hash(b+'|'+MG.P.fam.h[0])).slice(0,16);}
var PP=[];
async function gift(i){var u=await link(PP[i]);MG.ev('mg_fam_gift');MG.share('2027년 '+PP[i].n+' 운세 달력','2027년 달마다 좋은 일, 조심할 일을 정리한 거예요. 눌러서 보세요 🧧',u);}
function poster(){var P=PP,W=1080,n=P.length,H=1920,c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d'),im=new Image();
 im.onload=function(){x.fillStyle='#fff6e6';x.fillRect(0,0,W,H);x.fillStyle='#22304d';x.fillRect(0,0,W,330);x.textAlign='center';x.fillStyle='#fff';x.font='700 78px Jua,sans-serif';x.textAlign='left';x.fillText('우리 가족 2027',70,165);x.font='40px Jua,sans-serif';x.fillStyle='#ffd9a8';x.fillText('붉은 양의 해, 서로 챙기는 달력',70,235);x.drawImage(im,W-330,52,290,290*im.height/im.width);
  var L=60,TW=W-120,mw=130,cw=(TW-mw)/n,y0=380,rh=108;x.textAlign='center';x.fillStyle='#43354b';x.font='bold '+(n>4?34:42)+'px sans-serif';P.forEach(function(p,i){x.fillText(p.n,L+mw+cw*(i+.5),y0+50);});
  var C=['','#d9e2f7','#f1ece0','#ffcf94'],D=['','#2c3f70','#5d5648','#7a3d00'];
  for(var m=0;m<12;m++){var y=y0+80+m*rh;x.fillStyle='#43354b';x.font='bold 44px sans-serif';x.fillText((m+1)+'월',L+mw/2-10,y+66);P.forEach(function(p,i){var k=lv(p.m[m].s);x.fillStyle=C[k];x.beginPath();x.roundRect?x.roundRect(L+mw+cw*i+5,y+5,cw-10,rh-10,20):x.rect(L+mw+cw*i+5,y+5,cw-10,rh-10);x.fill();x.fillStyle=D[k];x.font='bold '+(n>4?36:42)+'px sans-serif';x.fillText(tx(p,p.m[m].t)[0],L+mw+cw*(i+.5),y+68);});}
  var B=best(P),b=B.slice().sort(function(a,z){return z[1]-a[1];}).slice(0,2).sort(function(a,z){return a[0]-z[0];}).map(function(a){return a[0]+'월';}).join(' · ');x.fillStyle='#43354b';x.font='bold 44px sans-serif';x.fillText('다 같이 모이기 좋은 달  '+b,W/2,1835);x.font='28px sans-serif';x.fillStyle='#7a7163';x.fillText('전통 십신 풀이를 옮긴 재미 콘텐츠 · 운세보는 호랭이',W/2,1885);
  c.toBlob(function(bl){var u=URL.createObjectURL(bl);MG.$('po').innerHTML='<img src="'+u+'" alt="우리 가족 2027 달력" style="width:100%;border-radius:18px;margin-top:12px"><p class="note center">이미지를 길게 누르면 저장할 수 있어요</p><a class="btn w" download="2027-family.png" href="'+u+'">이미지 저장하기</a>';MG.$('po').scrollIntoView({behavior:'smooth',block:'start'});},'image/png');MG.ev('mg_fam_poster');};im.src='/img/tg-bag.webp';}
function demo(){DEMO=true;F=[{n:'나',b:'19840512'},{n:'배우자',b:'19861103'},{n:'엄마',b:'19580315'},{n:'아들',b:'20150827'}];draw();run(true);}
function run(sc){var ok=F.filter(function(m){return iso(m.b);}),bad=F.findIndex(function(m){return m.b&&!iso(m.b);});
 if(bad>=0&&sc){MG.$('fb'+bad).classList.add('bad');MG.$('fb'+bad).focus();alert(F[bad].n+' 생일을 다시 확인해 주세요. 예) 19580315');return;}
 if(ok.length<2){if(sc){var e=F.findIndex(function(m){return !iso(m.b);});alert('두 명 이상 생일을 넣어 주세요');if(e>=0)MG.$('fb'+e).focus();}return;}
 if(!DEMO)MG.save('mg-fam',JSON.stringify(ok));
 var P=PP=ok.map(info),U=MG.unlocked('fam')&&!DEMO,pr=pairs(P),B=best(P);
 var h=(DEMO?'<div class="card center" style="background:#fff8e9"><b>지금은 예시 가족이에요</b><p class="note" style="margin:4px 0 8px">실제 가족 생일을 넣으면 우리 집 표로 바뀌어요.</p><button class="btn w" onclick="mine()">우리 가족으로 바꾸기</button></div>':'')
 +'<div class="card fade"><h3>🐯 2027 양의 해, 우리 가족은</h3>'+P.map(function(p){var g=ZG[p.z],s=p.z===3||p.z===7||p.z===11;return '<div class="mrow" style="display:flex;justify-content:space-between;gap:8px;align-items:center;padding:10px 12px"><span><b>'+esc(p.n)+'</b> <small>'+p.y+'년생 '+MG.ANI[p.z][1].replace('강아지','개')+'띠</small></span><span style="font-weight:800;color:'+GC[g]+'">'+GN[g]+(s?' <small>· 날삼재</small>':'')+'</span></div>';}).join('')+'<p class="note">띠는 입춘 기준이에요. 아래 달력은 태어난 날(일주) 기준이라 띠와 다르게 나올 수 있어요.</p></div>'
 +'<div class="card" id="cal"><h3>📅 우리 가족 2027 달력</h3><p class="note" style="margin:0">주황은 힘이 실리는 달, 파랑은 쉬어 갈 달이에요'+(U?'':' · 1~3월 무료')+'</p>'+grid(P,U?12:3)+'</div>'
 +'<div class="card"><h3>👑 이달의 주인공과 챙겨 줄 사람</h3>'+monthly(P,U?12:1)+(U?'':'<div class="lock"><span>2월~12월</span><span>🔒</span></div>')+'</div>'
 +'<div class="card"><h3>💞 가족 사이 관계</h3>'+pr.slice(0,U?99:1).map(pairH).join('')+(!U&&pr.length>1?'<div class="lock" style="margin-top:10px"><span>'+esc(pr[1][0].n)+' × '+esc(pr[1][1].n)+(pr.length>2?' 외 '+(pr.length-2)+'쌍':'')+'</span><span>🔒</span></div>':'')+'<p class="note">태어난 날의 두 글자(일지의 합·충, 일간의 오행)로 풀었어요.</p></div>';
 if(U){var g2=B.slice().sort(function(a,z){return z[1]-a[1];}).slice(0,2).sort(function(a,z){return a[0]-z[0];}),sp=B.filter(function(a){return a[3].length;});
  h+='<div class="card"><h3>🧭 우리 집 한 해 계획</h3><ul style="padding-left:18px;margin:0"><li><b>다 같이 모이거나 여행 가기 좋은 달:</b> '+g2.map(function(a){return a[0]+'월';}).join(', ')+'</li><li><b>큰 지출을 의논하고 정할 달:</b> '+(sp.map(function(a){return a[0]+'월('+a[3].map(esc).join('·')+')';}).join(', ')||'없음')+'</li></ul></div>'
  +'<div class="card"><h3>🎁 가족마다 보내는 선물 링크</h3><p class="note" style="margin-top:0">받은 분은 코드 없이 자기 12개월 운세가 바로 열려요. 링크에 호칭과 생일이 들어 있으니 그분에게만 보내세요.</p>'+P.map(function(p,i){return '<div class="prs"><b>'+esc(p.n)+'</b><div style="font-size:.92rem;margin:6px 0">힘이 실리는 달: '+mons(p,function(c){return c.s>=16;})+'<br>'+(p.kid?'쉬어 갈 달: '+mons(p,function(c){return c.s<=10;}):'지출 조심할 달: '+mons(p,function(c){return c.t==='geopjae';}))+'</div><button class="btn ghost w" onclick="gift('+i+')">'+esc(p.n)+' 12개월 운세 보내기</button></div>';}).join('')+'</div>'
  +'<div class="card center"><h3>🖼️ 가족 달력 저장</h3><p class="note">가족 단톡방에 올리거나 배경화면으로 쓰세요.</p><button class="btn w" onclick="poster()">우리 가족 달력 만들기</button><div id="po"></div></div>';
  MG.unsticky();
 }else{h+=MG.payBox('fam',{kicker:'✦ 가족 '+P.length+'명',title:'우리 가족 2027년 전체 열기',items:['📅 가족 전원 12개월 달력을 표 하나로','👑 달마다 이달의 주인공과 챙겨 줄 사람','💞 가족 사이 관계 '+pr.length+'쌍 풀이','🎁 부모님 폰에서 코드 없이 열리는 12개월 운세 선물 링크','🖼️ 단톡방에 올릴 가족 달력 이미지','🧧 개인 신년운세(4,900원) 전체 포함'],seasonal:'사주에서 새해는 입춘(2027년 2월 4일)에 시작돼요. 설날(2월 7일)에 가족과 함께 보기 좋아요.',cta:'가족 '+P.length+'명 전체 보기'});MG.ev('mg_fam_paywall',{n:P.length});if(!DEMO)MG.sticky('🔓 우리 가족 12개월 전체 보기');}
 h+='<p class="note" style="margin-top:12px">일간과 달의 천간이 이루는 십신 관계로 풀이한 재미 콘텐츠이며 미래를 예측하지 않아요. 달은 절기를 경계로 바뀌어 양력 날짜와 며칠 차이가 날 수 있어요.</p>';
 MG.$('out').innerHTML=h;if(sc)MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_fam_run',{n:P.length,demo:DEMO?1:0});}
function mine(){DEMO=false;F=[{n:'나',b:dig(MG.load('mg-birth'))},{n:'배우자',b:''},{n:'엄마',b:''}];draw();MG.$('out').innerHTML='';MG.unsticky();MG.$('fi').scrollIntoView({behavior:'smooth'});}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();try{F=JSON.parse(MG.load('mg-fam')||'[]').filter(function(m){return m&&m.b;}).slice(0,6);}catch(e){F=[];}
 if(F.length<2)F=[{n:'나',b:dig(MG.load('mg-birth'))},{n:'배우자',b:''},{n:'엄마',b:''}];draw();run(false);
 if(MG.unlocked('fam')&&!MG.$('cal'))MG.$('fi').insertAdjacentHTML('afterbegin','<p class="center" style="margin:0 0 10px"><b>🔓 가족 리포트가 열렸어요.</b> 가족 생일을 넣어 주세요.</p>');});
</script>'''
    return page('/family', '가족 신년운세 2027 — 온 가족 운세를 한 장으로 | 운세보는 호랭이', '부모님·배우자·아이 생일을 넣으면 2027년 1~12월 누구에게 언제 힘이 실리는지 표 하나로 정리. 가족 사이 관계와 1~3월 달력은 무료.', '우리 가족 2027년 운세', body, js, faq, [('가족 신년운세', '/family')], og_title='우리 가족 2027년, 누구에게 언제 힘이 실릴까?', kw='가족 신년운세,2027 가족 운세,부모님 신년운세,가족 사주', og_img='/img/og/family.jpg')


def pages():
    return {'family.html': family()}
