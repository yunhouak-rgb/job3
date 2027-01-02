/* 구매자용 내려받기: 요약 카드, 배경화면, 전체 리포트(PDF) */
(function(){
var N='#2f4268',R='#c4472f',O='#e08a3c',G='#5b8f6a',K='#2c3142',S='#6f6759',L='#e7dac6',P='#fbf4e6',W='#fffdf8';
var SF='Pretendard,"Apple SD Gothic Neo","Malgun Gothic",sans-serif',TF='"Gowun Batang",'+SF;
var AN=['직장','재물','연애','사람'],AC=[N,O,'#cf5f6e',G];
var HOL=["1일 새해 첫날", "4일 입춘 · 6~9일 설 연휴", "1일 삼일절", "", "3일 대체공휴일 · 5일 어린이날 · 13일 부처님오신날", "6일 현충일", "17일 제헌절 · 19일 대체공휴일", "15일 광복절 · 16일 대체공휴일", "14~16일 추석 연휴", "4일·11일 대체공휴일 (이틀 다 월요일)", "", "25일 성탄절 · 27일 대체공휴일"],SON=[[6, 7, 16, 17, 26, 27], [5, 6, 15, 16, 25, 26], [7, 16, 17, 26, 27], [5, 6, 15, 16, 25, 26], [5, 14, 15, 24, 25], [3, 4, 13, 14, 23, 24], [3, 12, 13, 22, 23], [1, 10, 11, 20, 21, 30, 31], [9, 10, 19, 20, 29], [8, 9, 18, 19, 28], [6, 7, 16, 17, 26, 27], [6, 7, 16, 17, 26, 27]];
var ACT=['평가·면담·지원은 이때','저축·계약 조건을 정할 때','소개·고백·여행에 좋은 때','모임·부탁·화해에 좋은 때'];
var MM=[["새해 계획은 한 가지만 골라 바로 시작해 보세요.", "한 해 돈 쓸 일을 달력에 먼저 적어 두세요.", "새해라고 무리하지 말고 잠과 식사부터 챙기세요."], ["입춘과 설이 있는 달이라 새로 시작하는 일에 힘이 붙어요.", "설 전에 세뱃돈과 선물 예산을 먼저 정해 두세요.", "설 연휴에는 부탁을 다 들어주려 하지 말고 쉬는 날을 하루 남겨 두세요."], ["봄이 시작되는 때, 미뤄 둔 신청이나 배움을 시작하기 좋아요.", "옷장과 서류를 정리하면 할 일이 또렷해져요.", "날이 풀려도 서두르지 말고 준비만 해 두세요."], ["꽃 피는 때라 나들이 약속 하나가 좋은 인연으로 이어질 수 있어요.", "봄맞이 지출이 늘기 쉬우니 한도를 정해 두세요.", "사람 많은 자리보다 조용한 산책이 도움이 돼요."], ["가족 행사가 많은 달, 먼저 연락하면 관계가 한결 부드러워져요.", "선물비와 외식비는 월초에 봉투로 나눠 두세요.", "가족 행사는 한 번에 몰지 말고 두 번으로 나눠 보세요."], ["한 해의 절반, 잘된 일을 하나 더 키우기 좋은 때예요.", "상반기에 쓴 돈과 남은 돈을 한 번 맞춰 보세요.", "새 일을 벌이기보다 벌여 둔 일을 줄이는 달로 삼으세요."], ["휴가 전에 중요한 일을 먼저 끝내면 결과가 좋아요.", "휴가비는 떠나기 전에 정한 만큼만 쓰세요.", "더위에 판단이 급해지기 쉬우니 큰 결정은 시원해진 뒤로 미루세요."], ["쉬면서 떠오른 생각을 적어 두면 하반기 일감이 돼요.", "연휴가 끝난 뒤 생활 리듬부터 되찾으세요.", "약속을 줄이고 몸을 식히는 시간을 따로 잡으세요."], ["추석이 있는 달, 오래 못 본 사람과 이야기가 잘 풀려요.", "명절 비용은 가족과 미리 나눠 정하세요.", "명절 자리에서는 돈 이야기와 비교하는 말을 피하세요."], ["선선해지는 때, 미뤄 둔 만남과 결정을 앞당겨 보세요.", "연말까지 할 일을 세 가지로 추려 보세요.", "월요일 연휴가 두 번 있으니 하루는 온전히 쉬세요."], ["한 해 성과를 정리해 필요한 곳에 보여 주기 좋은 때예요.", "김장·난방처럼 겨울 준비에 드는 돈을 먼저 챙기세요.", "찬 바람이 불 때는 일정을 하나 덜어 내세요."], ["올해 도와준 사람에게 인사를 전하면 내년으로 이어져요.", "연말 모임은 꼭 가고 싶은 곳만 고르세요.", "마무리하지 못한 일은 내년 목록으로 넘겨도 괜찮아요."]],ZA=["가족이나 오래된 친구와는 짐작하지 말고 먼저 물어보세요.", "이사·이직처럼 움직일 일이 있다면 일정을 넉넉하게 잡으세요.", "띠보다 달마다의 흐름을 보고 움직이는 편이 잘 맞아요.", "혼자 하기 버거운 일은 함께할 사람을 먼저 찾아보세요.", "큰 굴곡이 적은 해라 꾸준히 해 온 일을 이어 가기 좋아요.", "마음먹은 일은 상반기에 시작해 보세요.", "주변에서 건네는 제안을 한 번 더 살펴보세요.", "나를 돌아보고 생활 습관을 새로 정하기 좋은 해예요.", "띠보다 달마다의 흐름을 보고 움직이는 편이 잘 맞아요.", "큰 굴곡이 적은 해라 꾸준히 해 온 일을 이어 가기 좋아요.", "약속과 계약은 말로만 두지 말고 적어 두세요.", "사람을 통해 들어오는 소식에 귀를 열어 두세요."];
var MIN={jeonggwan:'인정·안정',pyeongwan:'압박·변화',jeongjae:'차곡차곡',pyeonjae:'기회 확장',siksin:'여유·결과',sanggwan:'표현력',jeongin:'도움·문서',pyeonin:'깊은 생각',bigyeon:'나란히',geopjae:'지출 조심'};
var x,cv;
function mk(w,h){cv=document.createElement('canvas');cv.width=w;cv.height=h;x=cv.getContext('2d');x.textBaseline='alphabetic';return cv;}
function rr(a,b,w,h,r,f,st,lw){x.beginPath();if(typeof r==='number')r=[r,r,r,r];x.moveTo(a+r[0],b);x.arcTo(a+w,b,a+w,b+h,r[1]);x.arcTo(a+w,b+h,a,b+h,r[2]);x.arcTo(a,b+h,a,b,r[3]);x.arcTo(a,b,a+w,b,r[0]);x.closePath();if(f){x.fillStyle=f;x.fill();}if(st){x.strokeStyle=st;x.lineWidth=lw||2;x.stroke();}}
function t(s,a,b,z,c,o){o=o||{};var w=o.w||700,F=o.t?TF:SF;x.textAlign=o.a||'left';x.fillStyle=c||K;x.font=w+' '+z+'px '+F;if(o.m)while(x.measureText(s).width>o.m&&z>16){z-=1;x.font=w+' '+z+'px '+F;}x.fillText(s,a,b);return x.measureText(s).width;}
/* 낱말 단위 줄바꿈, 마지막 y를 돌려준다 */
function para(s,a,b,mw,z,lh,c,o){o=o||{};x.font=(o.w||500)+' '+z+'px '+(o.t?TF:SF);var ws=s.split(' '),l='',y=b,ls=[];ws.forEach(function(q){var n=l?l+' '+q:q;if(x.measureText(n).width>mw&&l){ls.push(l);l=q;}else l=n;});ls.push(l);x.fillStyle=c||K;x.textAlign=o.a||'left';ls.forEach(function(q,i){x.fillText(q,a,y+i*lh);});return y+(ls.length-1)*lh;}
function im(src){return new Promise(function(r){var a=new Image();a.onload=function(){r(a);};a.onerror=function(){r(null);};a.src=src;});}
function pic(a,l,b,w){if(!a)return;x.drawImage(a,l,b,w,w*a.naturalHeight/a.naturalWidth);}
function clean(s){return s.replace(/^[^가-힣A-Za-z0-9]+/,'');}
function tot(k){return TG[k][1].reduce(function(a,b){return a+b;},0);}
function lvl(k){var s=tot(k);return s>=15?2:s<=10?0:1;}
var LC=['#aeb9cc','#e9c583',O],LN3=['쉬어 가기','보통','힘 실림'];
function ms(a){return a.length?a.map(function(m){return parseInt(m,10);}).join('·')+'월':'고르게 무난';}
async function fonts(){try{var f=document.fonts,s='2027정미년붉은양의해운세월직장재물연애사람';await Promise.race([Promise.all(['500','700','800'].map(function(w){return f.load(w+' 40px Pretendard',s);}).concat([f.load('700 60px "Gowun Batang"',s+D.name+D.zname+'띠의 나는 어떤 해일까, 열두 달 한눈에 보기 분야별로 이렇게 써 보세요 나의 메모 좋은 달 흐름 와 양 신년 조심할 올해 꼭 하고 싶은 일 잡아 둘 약속 미뤄 새 복 많이 받으 0123456789·')])),new Promise(function(r){setTimeout(r,4000);})]);}catch(e){}}
var D,I={};
async function prep(d){D=d;await fonts();var q=[['ani','z'+d.br],['fan','tg-fan'],['read','tg-read'],['bag','tg-bag'],['up','tg-up'],['bow','tg-bow'],['shh','tg-shh'],['yang','p-ny27']];
 await Promise.all(q.map(async function(a){if(!I[a[0]]||a[0]==='ani')I[a[0]]=await im('/img/'+a[1]+'.webp');}));}
function bars(l,b,w,h,big){var n=12,g=w/n;D.rows.forEach(function(r,i){var s=tot(r[1]),v=lvl(r[1]),bh=h*(.22+.78*(s-7)/10),cx=l+g*i;rr(cx+g*.16,b+h-bh,g*.68,bh,[12,12,4,4],LC[v]);t((i+1)+(big?'월':''),cx+g/2,b+h+(big?44:42),big?28:30,v===2?R:S,{a:'center',w:v===2?800:700});});x.fillStyle=L;x.fillRect(l,b+h,w,3);}
function legend(l,b,z){[2,1,0].forEach(function(v){rr(l,b-z*.8,z*.85,z*.85,6,LC[v]);l+=z*1.2;l+=t(LN3[v],l,b,z,S)+z*1.2;});}
/* 1. 요약 카드 */
function card(){mk(1080,1920);x.fillStyle=P;x.fillRect(0,0,1080,1920);
 rr(0,0,1080,470,[0,0,56,56],N);x.save();x.beginPath();x.rect(0,0,1080,470);x.clip();x.fillStyle='rgba(255,255,255,.06)';x.beginPath();x.arc(870,300,270,0,7);x.fill();x.restore();pic(I.ani,690,124,346);
 t('2027 정미년 · 나의 한 해',70,120,38,'#f2cf93');t(D.name,70,226,92,'#fff',{t:1,m:600});t(D.birth+' · '+D.ilju,70,290,32,'#c9d3e6',{m:600});
 para(D.year1,70,366,590,38,54,'#fff',{w:700});
 var y=506;rr(50,y,980,372,34,W,L);t('열두 달 흐름',90,y+66,42,N,{t:1});legend(548,y+62,26);bars(84,y+104,912,196);
 y=902;[[D.LS.job],[D.LS.money],[D.LS.love],[D.LS.ppl]].forEach(function(r,i){var l=50+(i%2)*498,b=y+Math.floor(i/2)*250;rr(l,b,482,232,34,W,L);rr(l+30,b+30,118,50,25,AC[i]);t(AN[i]+'운',l+89,b+66,30,'#fff',{a:'center',w:800});t('좋은 달',l+164,b+66,28,S);t(ms(r[0]),l+30,b+146,58,K,{w:800,m:422});t(ACT[i],l+30,b+196,28,S,{m:424});});
 y=1412;rr(50,y,980,196,34,'#fbe6df','#efc4b7');t('조심할 달',90,y+62,40,R,{t:1});
 t('큰 지출·보증',90,y+124,30,S);t(D.LS.cau.length?ms(D.LS.cau):'없음',290,y+126,40,K,{w:800});t('답장·말다툼',90,y+172,30,S);t(D.LS.talk.length?ms(D.LS.talk):'없음',290,y+174,40,K,{w:800});
 t(D.LS.cau.length?'큰 결제는 한 달 미루기':'평소대로 지출 관리',560,y+124,30,K,{m:440});t(D.LS.talk.length?'보내기 전에 한 번 더 읽기':'편하게 마음 표현하기',560,y+172,30,K,{m:440});
 pic(I.bag,60,1640,230);t('가장 힘이 실리는 달',330,1722,34,S);t(D.LS.top.join('·')+'월',330,1792,64,R,{w:800});t('운세보는 호랭이 · 재미로 보는 풀이',330,1856,28,S);return cv;}
/* 2. 배경화면: 위 40%는 시계와 알림 자리로 비운다 */
function wall(){mk(1080,2340);var g=x.createLinearGradient(0,0,0,2340);g.addColorStop(0,'#f6dfb8');g.addColorStop(.5,'#faeed6');g.addColorStop(1,'#f3dcc0');x.fillStyle=g;x.fillRect(0,0,1080,2340);x.fillStyle='rgba(224,138,60,.16)';x.beginPath();x.arc(540,1130,360,0,7);x.fill();
 pic(I.ani,340,900,400);rr(110,1260,860,650,48,W,L);t('2027 '+D.name+'의 좋은 달',540,1346,48,N,{a:'center',t:1,m:780});
 [D.LS.job,D.LS.money,D.LS.love,D.LS.ppl].forEach(function(a,i){var b=1384+i*100;rr(160,b+12,150,64,32,AC[i]);t(AN[i],235,b+56,34,'#fff',{a:'center',w:800});t(ms(a),350,b+62,52,K,{w:800,m:570});});
 x.fillStyle=L;x.fillRect(160,1800,760,2);t('지출 조심  '+(D.LS.cau.length?ms(D.LS.cau):'없음')+'   ·   말조심  '+(D.LS.talk.length?ms(D.LS.talk):'없음'),540,1866,36,R,{a:'center',w:800,m:760});return cv;}
/* 3. 12개월 전체 리포트 (A4 비율, 11쪽) */
var PW=1080,PH=1528,TOTAL=11;
function page(n,title,sub){mk(PW,PH);x.fillStyle=P;x.fillRect(0,0,PW,PH);if(title){t(title,70,132,60,N,{t:1});if(sub)t(sub,70,186,30,S,{m:940});}t('운세보는 호랭이',70,PH-44,26,'#9a907f');t(n+' / '+TOTAL,PW-70,PH-44,26,'#9a907f',{a:'right'});return cv;}
function p1(){mk(PW,PH);x.fillStyle=N;x.fillRect(0,0,PW,PH);x.strokeStyle='#d9b777';x.lineWidth=3;x.strokeRect(44,44,PW-88,PH-88);x.lineWidth=1;x.strokeRect(58,58,PW-116,PH-116);
 t('2027 정미년',540,220,46,'#f2cf93',{a:'center'});t('나의 신년운세',540,330,100,'#fff',{a:'center',t:1});x.fillStyle='rgba(255,255,255,.08)';x.beginPath();x.arc(540,710,300,0,7);x.fill();pic(I.ani,300,460,480);
 rr(170,1030,740,250,36,W);t(D.name,540,1130,72,R,{a:'center',t:1,m:660});t(D.birth,540,1190,36,K,{a:'center'});t(D.ilju+' · '+D.zname+'띠',540,1240,32,S,{a:'center'});
 t('열두 달 직장 · 재물 · 연애 · 사람 운',540,1376,34,'#c9d3e6',{a:'center'});return cv;}
function p2(){page(2,'2027년, 나는 어떤 해일까','태어난 날과 2027년의 관계로 본 한 해 흐름');rr(50,226,980,360,34,W,L);rr(90,266,16,44,8,R);t('“'+TG[D.yt][0]+'”의 해 · '+MIN[D.yt],124,302,42,R,{w:800});var yy=para(D.year,90,372,900,36,56,K);para('가장 힘이 실리는 달은 '+D.LS.top.join('·')+'월'+(D.LS.cau.length?', 지출을 조심할 달은 '+ms(D.LS.cau)+'이에요.':'이에요.'),90,Math.max(yy+58,540),900,34,50,R,{w:800});
 rr(50,614,980,412,34,W,L);t('열두 달 흐름',90,682,42,N,{t:1});legend(540,680,28);bars(84,724,912,226,1);
 rr(50,1054,980,238,34,W,L);t(D.zname+'띠와 양의 해',90,1122,42,N,{t:1});t(D.zrel,90,1184,35,K,{m:900});para(ZA[D.zb],90,1242,900,34,50,S);
 rr(50,1320,980,120,34,D.sam?'#fbe6df':'#e6eee2');t(D.sam?'2027년은 삼재가 끝나는 해(날삼재)예요. 마무리에 힘쓰세요.':'2027년은 '+D.zname+'띠의 삼재가 아니에요.',540,1394,34,D.sam?R:G,{a:'center',w:800,m:900});return cv;}
function p3(){page(3,'열두 달 한눈에 보기','인쇄해서 붙여 두고 보기 좋은 쪽이에요');D.rows.forEach(function(r,i){var l=50+(i%3)*332,b=226+Math.floor(i/3)*304,v=lvl(r[1]),A=TG[r[1]][1];rr(l,b,316,288,28,W,L);rr(l,b,316,70,[28,28,0,0],LC[v]);t((i+1)+'월',l+24,b+50,42,v===2?'#fff':K,{w:800});t(LN3[v],l+292,b+46,26,v===2?'#fff':K,{a:'right'});t(MIN[r[1]],l+24,b+116,34,K,{w:800,m:270});
  AN.forEach(function(n,k){var q=b+152+k*34;t(n,l+24,q+10,26,S);for(var j=0;j<5;j++)rr(l+98+j*40,q-12,34,20,6,j<A[k]?AC[k]:'#ece4d5');});});return cv;}
function mon(i,b){var r=D.rows[i],k=r[1],T=TG[k],A=T[1],v=lvl(k),h=620;rr(50,b,980,h,34,W,L);rr(50,b,190,150,[34,0,34,0],LC[v]);t((i+1)+'월',145,b+100,70,v===2?'#fff':K,{a:'center',w:800});
 t(T[2],272,b+66,44,N,{w:800,m:720});t(D.gz(r[0])+' · '+T[0]+' · '+LN3[v],272,b+116,28,S);
 AN.forEach(function(n,q){var l=90+q*232,y=b+186;t(n,l,y+22,28,S);for(var j=0;j<5;j++)rr(l+66+j*28,y,23,24,6,j<A[q]?AC[q]:'#ece4d5');});
 var y=para(T[3],90,b+256,900,33,44,K);t(MM[i][2-v],90,y+48,31,R,{m:900,w:800});y=b+416;var R2=clean(D.rel(r[0][2])||'');
 rr(90,y,440,96,20,'#e6eee2');t('해볼 일',112,y+38,25,G,{w:800});t(TIP[k][0],112,y+76,29,K,{m:398});rr(550,y,440,96,20,'#fbe6df');t('조심할 일',572,y+38,25,R,{w:800});t(TIP[k][1],572,y+76,29,K,{m:398});
 y=b+h-28;t('손 없는 날 '+SON[i].join('·')+'일'+(HOL[i]?'   |   '+HOL[i]:''),90,y,27,S,{m:900});if(R2)t(R2.replace('내 일지와','태어난 날과'),90,y-42,27,'#8a5a1c',{m:900,w:800});}
function pm(n){var a=(n-4)*2;page(n,(a+1)+'월 · '+(a+2)+'월');mon(a,164);mon(a+1,800);return cv;}
function p10(){page(10,'분야별로 이렇게 써 보세요','좋은 달에 일정을 먼저 잡아 두면 한 해가 편해져요');
 var U=[['직장운',D.LS.job,'연봉·평가 면담, 이직 지원, 자격시험 접수','맡고 싶은 일을 먼저 말해 보기'],['재물운',D.LS.money,'적금 가입, 보험·통신비 다시 비교','받을 돈과 줄 돈 정리하기'],['연애운',D.LS.love,'소개받기, 고백, 부부·연인 여행 예약','미뤄 둔 고마운 마음 전하기'],['사람 운',D.LS.ppl,'동창·친척 모임, 도움 부탁, 화해','오래 연락 못 한 사람에게 안부 전화']];
 U.forEach(function(u,i){var b=226+i*222;rr(50,b,980,204,34,W,L);rr(50,b,280,204,[34,0,0,34],AC[i]);t(u[0],190,b+80,44,'#fff',{a:'center',t:1});t(ms(u[1]),190,b+144,46,'#fff',{a:'center',w:800,m:250});t('일정 잡기',366,b+58,25,AC[i],{w:800});t(u[2],366,b+98,32,K,{m:630});t('한 걸음 더',366,b+140,25,AC[i],{w:800});t(u[3],366,b+180,32,K,{m:630});});
 rr(50,1124,980,300,34,'#fbe6df','#efc4b7');t('조심할 달',90,1194,42,R,{t:1});t('지출·큰 결정',90,1262,30,S);t(D.LS.cau.length?ms(D.LS.cau):'없음',300,1264,42,K,{w:800});t(D.LS.cau.length?'큰 결제·보증은 다음 달로':'평소처럼 관리하면 충분',520,1262,30,K,{m:470});t('말조심',90,1330,30,S);t(D.LS.talk.length?ms(D.LS.talk):'없음',300,1332,42,K,{w:800});t(D.LS.talk.length?'답장은 한 번 더 읽고 보내기':'편하게 마음 표현하기',520,1330,30,K,{m:470});t('가장 힘이 실리는 달은 '+D.LS.top.join('·')+'월이에요. 중요한 일은 이때로 모아 보세요.',90,1394,30,K,{w:800,m:900});return cv;}
function p11(){page(11,'나의 2027년 메모','인쇄해서 쓰거나, 휴대폰에서 그림 위에 적어 보세요');['올해 꼭 하고 싶은 일','좋은 달에 잡아 둘 약속','조심할 달에 미뤄 둘 일'].forEach(function(s,i){var b=226+i*290;rr(50,b,980,270,34,W,L);t(s,90,b+62,40,N,{t:1});x.fillStyle=L;for(var j=0;j<3;j++){rr(90,b+98+j*54,30,30,8,null,'#cdbfa6',3);x.fillStyle=L;x.fillRect(140,b+128+j*54,850,2);}});
 pic(I.bow,70,1120,250);t('새해 복 많이 받으세요',350,1190,48,R,{t:1});para('사주에서 새해는 입춘(2월 4일)에 시작돼요. 달은 절기를 따라 바뀌어 양력 날짜와 며칠 차이가 날 수 있어요.',350,1246,650,29,44,S);
 para('일간과 월 천간의 관계(십신)로 풀이한 재미 콘텐츠이며, 미래를 예측하지 않아요.',70,1432,940,25,36,'#9a907f');return cv;}
function draw(n){return n===1?p1():n===2?p2():n===3?p3():n<10?pm(n):n===10?p10():p11();}
function blob(c){return new Promise(function(r){c.toBlob(r,'image/jpeg',.9);});}
/* JPEG 쪽들을 PDF로 묶는다 */
async function pdf(js){var e=new TextEncoder(),out=[],len=0,off=[],n=js.length;function w(s){var b=typeof s==='string'?e.encode(s):s;out.push(b);len+=b.length;}function ob(i,s){off[i]=len;w(i+' 0 obj\n'+s+'\nendobj\n');}
 w('%PDF-1.4\n');w(new Uint8Array([37,226,227,207,211,10]));ob(1,'<</Type/Catalog/Pages 2 0 R>>');ob(2,'<</Type/Pages/Count '+n+'/Kids['+js.map(function(_,i){return (3+i*3)+' 0 R';}).join(' ')+']>>');
 for(var i=0;i<n;i++){var a=3+i*3,d=new Uint8Array(await js[i].arrayBuffer()),c='q 595 0 0 842 0 0 cm /I Do Q';ob(a,'<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 842]/Resources<</XObject<</I '+(a+1)+' 0 R>>>>/Contents '+(a+2)+' 0 R>>');
  off[a+1]=len;w((a+1)+' 0 obj\n<</Type/XObject/Subtype/Image/Width '+PW+'/Height '+PH+'/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length '+d.length+'>>\nstream\n');w(d);w('\nendstream\nendobj\n');ob(a+2,'<</Length '+c.length+'>>\nstream\n'+c+'\nendstream');}
 var x0=len,m=3+n*3;w('xref\n0 '+m+'\n0000000000 65535 f \n');for(i=1;i<m;i++)w(('000000000'+off[i]).slice(-10)+' 00000 n \n');w('trailer\n<</Size '+m+'/Root 1 0 R>>\nstartxref\n'+x0+'\n%%EOF');return new Blob(out,{type:'application/pdf'});}
MG.rep={card:async function(d){await prep(d);return blob(card());},wall:async function(d){await prep(d);return blob(wall());},
 full:async function(d,cb){await prep(d);var a=[];for(var n=1;n<=TOTAL;n++){a.push(await blob(draw(n)));if(cb)cb(n,TOTAL);await new Promise(function(r){setTimeout(r,0);});}return {pages:a,pdf:await pdf(a)};}};
MG._r={mk:mk,rr:rr,t:t,para:para,im:im,pic:pic,blob:blob,pdf:pdf,PW:PW,PH:PH};
})();
