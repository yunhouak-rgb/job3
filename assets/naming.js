/* 호랭이 작명 엔진 — 사주 4기둥(절기는 태양 황경 계산, 한국천문연구원 값과 수 분 이내), 발음오행(운해본 다수설), 원획 수리 4격 */
var NM={H:null};
NM.load=async function(){if(NM.H)return NM.H;var r=await fetch('/assets/hanja.json');NM.H=await r.json();return NM.H;};
NM.lam=function(ms){var T=(ms/86400000+2440587.5-2451545)/36525,rad=Math.PI/180;
 var L0=280.46646+36000.76983*T+0.0003032*T*T,M=(357.52911+35999.05029*T-0.0001537*T*T)*rad;
 var C=(1.914602-0.004817*T-0.000014*T*T)*Math.sin(M)+(0.019993-0.000101*T)*Math.sin(2*M)+0.000289*Math.sin(3*M);
 var O=(125.04-1934.136*T)*rad;return((L0+C-0.00569-0.00478*Math.sin(O))%360+360)%360;};
// y,m,d: 양력, t: 분(0~1439) 또는 null
NM.pillars=function(y,m,d,t){var tm=(t==null)?720:t,ms=Date.UTC(y,m-1,d,0,0)+tm*60000-9*3600000,lam=NM.lam(ms);
 var Y=y;if(m<=2&&lam>=270&&lam<315)Y=y-1;if(m===1)Y=y-1;
 var yi=((Y-4)%60+60)%60,ys=yi%10,yb=yi%12,k=Math.floor(((lam-315+360)%360)/30),mb=(2+k)%12,mst=((ys%5)*2+2+k)%10;
 var di=MG.dayIdx(y,m,d,t!=null&&t>=1410),ds=di%10,db=di%12,P=[[ys,yb],[mst,mb],[ds,db]];
 if(t!=null){var hb=Math.floor(((t+30)%1440)/120),hs=((ds%5)*2+hb)%10;P.push([hs,hb]);}
 var edge=[315,345,15,45,75,105,135,165,195,225,255,285].some(function(a){var dd=Math.abs(((lam-a+540)%360)-180);return dd<0.05;});
 return{P:P,ds:ds,db:db,edge:edge,hasT:t!=null};};
NM.count=function(P){var c=[0,0,0,0,0];P.forEach(function(p){c[MG.el(p[0])]++;c[MG.BEL[p[1]]]++;});return c;};
NM.EL=['목','화','토','금','수'];NM.ELH=['木','火','土','金','水'];
// 발음오행(운해본 기준): ㄱㅋ목 ㄴㄷㄹㅌ화 ㅇㅎ토 ㅅㅈㅊ금 ㅁㅂㅍ수
NM.CHO=[0,0,1,1,1,1,4,4,4,3,3,2,3,3,3,0,1,4,2];
NM.sound=function(ch){var c=ch.charCodeAt(0)-0xAC00;if(c<0||c>11171)return -1;return NM.CHO[Math.floor(c/588)];};
NM.rel=function(a,b){if(a===b)return['비화','same'];if((a+1)%5===b)return['상생','good'];if((b+1)%5===a)return['상생','good'];return['상극','bad'];};
// 81수: 두 자료가 모두 길로 본 수 / 모두 흉으로 본 수 / 자료마다 다른 수
NM.GIL=[1,3,5,6,7,8,11,13,15,16,17,18,21,23,24,25,29,31,32,33,35,37,38,39,41,45,47,48,52,57,61,63,65,67,68,81];
NM.MIX=[49,51,58,73,75,77];
NM.suri=function(n){if(n>81)n=((n-1)%80)+1;return NM.GIL.indexOf(n)>=0?'g':NM.MIX.indexOf(n)>=0?'m':'b';};
NM.gyeok=function(s,a,b){return{won:a+b,hyeong:s+a,i:s+b,jeong:s+a+b};};
NM.score=function(o){/* o:{s,a,b strokes, sur,n1,n2 syllables, weak:[el]} */
 var g=NM.gyeok(o.s,o.a,o.b),pts=0,parts={};
 var sp=0;['won','hyeong','i','jeong'].forEach(function(k){var r=NM.suri(g[k]);sp+=r==='g'?12.5:r==='m'?6:0;});parts.suri=sp;
 var e0=NM.sound(o.sur),e1=NM.sound(o.n1),e2=NM.sound(o.n2),fp=0;[[e0,e1],[e1,e2]].forEach(function(x){var r=NM.rel(x[0],x[1])[1];fp+=r==='good'?12.5:r==='same'?8:0;});parts.flow=fp;
 var bp=5;if(o.weak.indexOf(e1)>=0||o.weak.indexOf(e2)>=0)bp=25;else if(o.weak.some(function(w){return(e1+1)%5===w||(e2+1)%5===w;}))bp=12;parts.bal=bp;
 return{total:Math.round(sp+fp+bp),parts:parts,g:g,e:[e0,e1,e2]};};
NM.weak=function(c){var mn=Math.min.apply(null,c);return c.map(function(v,i){return v===mn?i:-1;}).filter(function(i){return i>=0;});};
NM.F1='가건경규기나다도동라려명미민보서선성세소수승시아여연예우유윤은이재정제주준지진채초태하한해현호희로온';
NM.F2='결겸경규나담도람랑린민별빈서솔수아안연영온우원윤율은인재정준지진찬채하한해현호후훈희혁이주유';
// 한 음절에서 뜻 있는 BMP 한자 상위 n개
NM.POSW=new RegExp("^(밝|빛|아름|맑|착할|어질|지혜|슬기|상서|복$|기쁠|편안|구슬|옥|꽃|향기|높을|넓을|뛰어날|은혜|사랑|고울|빼어날|영화|화목|바를|곧을|굳셀|의로울|윤택|비단|보배|하늘|봄|노래|클|훌륭|순할|온화|따뜻|즐거울|넉넉|이룰|펼|진실|참|성할|도울|날개|별|해|물맑|빛날|어여쁠|총명|재주|학문|글|준걸|영특|평화|평안|기를|베풀)");
NM.POS={test:function(m){return m.split(/\s+/).some(function(w){return NM.POSW.test(w);});}};
NM.NEGW=/^(죽을|병|병들|앓을|쥐|도둑|원망할|근심|슬플|미칠|썩을|벌레|똥|주검|상할|해칠|망할|거짓|어지러울|울|탐할|음란할|미워할|나쁠|가난할|흉할|괴로울|다툴|싸울|천할|더러울|게으를|어리석을|무덤|귀신|피|독|범할|간사할|사나울|두려울|부끄러울|헐|깨질|망령될|잃을|굽을|막힐|어두울|부스럼|종기|여윌|버릴|성낼|걱정|고달플|외로울|홀아비|과부|형벌|감옥|종|첩|술|오랑캐|꾸짖을|헤어질|진흙|술통|더위|추울|벨|칼|가시|쓸개|돼지|개|뱀|여우|원숭이|파리|모기|소|고기|아플|늙을|게|두꺼비|올빼미|까마귀|구더기|지렁이|노할|미혹할|흐릴|병이름|약이름|풀이름|벌레이름|물고기이름|새이름)$/;
NM.NEG={test:function(m){return m.split(/\s+/).some(function(w){return NM.NEGW.test(w);});}};
NM.good=function(x){return x[2]&&x[1]>0&&x[0].codePointAt(0)<=0xFFFF&&!NM.NEG.test(x[2]);};
// 이름에 흔히 쓰는 한자(우선 후보)
NM.PREF='潤允胤瑞舒書序雅娥俊準峻浚宇佑祐雨賢炫鉉玄夏河賀廈潾璘麟智知志地道度渡是時始施利伊怡梨安晏周柱珠株浩昊鎬晧恩銀垠殷辰眞珍振娟姸淵延娜羅裕柔由侑秀洙守修壽彩采埰泰太五悟旿路魯雲運善宣瑄禮藝叡睿元媛苑沅玟旼敏珉潔結律栗溫穩彬斌率潭談素昭炤多景炅承昇在宰正定晶庭建健奎圭璃里熙希喜禧厚后勳熏榮英映瑛衡亨勇昱煜昶燦讚贊鉉炯熹昕瀅彦唯維瑜允倫胤芝至池朱宙州潤主優右友羽祐有遊'
NM.BAD='逝何耳樽遂死亡哀悲殃苦病疾鬼喪葬墓屍尸刑獄奴婢妾寡孤貧賤';NM.top=function(syl,n){var L=(NM.H[syl]||[]).filter(function(x){return NM.good(x)&&x[3]>=1&&NM.BAD.indexOf(x[0])<0;});var r=function(x){return(NM.PREF.indexOf(x[0])>=0?0:4)+(x[3]===2?0:2)+(NM.POS.test(x[2])?0:1);};L.sort(function(a,b){return r(a)-r(b);});return L.slice(0,n||6);};
// 최근 대법원 출생신고 상위 이름 목록(2022·2025·2026 공개 자료)에 오른 이름
NM.POP={m:'도윤 이준 하준 시우 도현 이안 태오 서준 선우 은우 수호 이현 도하 지호 우주 유준 은호 윤우 주원 시윤 우진 예준 로운 연우'.split(' '),
 f:'서아 서윤 하린 이서 하윤 아린 지안 지유 아윤 시아 윤서 지아 지우 유나 채이 수아 채아 도아 예린 유하 유주 채원 하은 나은 서연 리아'.split(' ')};
NM.SYL=function(g){var p=g==='a'?NM.POP.m.concat(NM.POP.f):NM.POP[g],f1={},f2={};p.forEach(function(n){f1[n[0]]=1;f2[n[1]]=1;});
 var ex1=g==='m'?'건경민승재정태현규':g==='f'?'다소예채하은수':'',ex2=g==='m'?'준현우호윤진원빈결겸율후훈혁재':g==='f'?'아윤린서유은연하희원주빈솔담온':'준윤우린서원빈결';
 ex1.split('').forEach(function(c){f1[c]=1;});ex2.split('').forEach(function(c){f2[c]=1;});return[Object.keys(f1),Object.keys(f2),p];};
NM.pick=function(s,a,b){var A=NM.top(a,12),B=NM.top(b,12),best=null,bq=-1,all=[];
 for(var p=0;p<A.length;p++)for(var q=0;q<B.length;q++){var g=NM.gyeok(s,A[p][1],B[q][1]);if(['won','hyeong','i','jeong'].every(function(k){return NM.suri(g[k])==='g';})){var qq=(NM.POS.test(A[p][2])?2:0)+(NM.POS.test(B[q][2])?2:0)+(A[p][3]===2?1:0)+(B[q][3]===2?1:0)+(NM.PREF.indexOf(A[p][0])>=0?3:0)+(NM.PREF.indexOf(B[q][0])>=0?3:0);all.push([qq,A[p],B[q]]);if(qq>bq){bq=qq;best=[A[p],B[q]];}}}
 if(!best||bq<2)return null;all.sort(function(x,y){return y[0]-x[0];});var alt=[];all.forEach(function(z){if(alt.length<3&&z[0]>=2&&!(z[1][0]===best[0][0]&&z[2][0]===best[1][0]))alt.push([z[1],z[2]]);});
 return{h:best,q:bq,alt:alt};};
NM.recommend=function(sur,sHan,weak,limit,gender){var s=sHan[1],G=NM.SYL(gender||'a'),seen={},pop=[],gen=[];
 var e0=NM.sound(sur),ok=function(a,b){var e1=NM.sound(a),e2=NM.sound(b);return NM.rel(e0,e1)[1]!=='bad'&&NM.rel(e1,e2)[1]!=='bad';};
 G[2].forEach(function(n){if(seen[n]||n[0]===sur||n[1]===sur||!ok(n[0],n[1]))return;seen[n]=1;var r=NM.pick(s,n[0],n[1]);if(!r)return;
  pop.push({ko:n,h:r.h,q:r.q,alt:r.alt,pop:1,sc:NM.score({s:s,a:r.h[0][1],b:r.h[1][1],sur:sur,n1:n[0],n2:n[1],weak:weak})});});
 G[0].forEach(function(a){G[1].forEach(function(b){var n=a+b;if(seen[n]||a===b||a===sur||b===sur||!ok(a,b))return;var e1=NM.sound(a),e2=NM.sound(b);if(!(weak.indexOf(e1)>=0||weak.indexOf(e2)>=0))return;seen[n]=1;
  var r=NM.pick(s,a,b);if(!r)return;gen.push({ko:n,h:r.h,q:r.q,alt:r.alt,pop:0,sc:NM.score({s:s,a:r.h[0][1],b:r.h[1][1],sur:sur,n1:a,n2:b,weak:weak})});});});

 if(pop.length+gen.length<12){G[0].forEach(function(a){G[1].forEach(function(b){var n=a+b;if(seen[n]||a===b||a===sur||b===sur||!ok(a,b))return;seen[n]=1;
  var r=NM.pick(s,a,b);if(!r)return;gen.push({ko:n,h:r.h,q:r.q,alt:r.alt,pop:0,sc:NM.score({s:s,a:r.h[0][1],b:r.h[1][1],sur:sur,n1:a,n2:b,weak:weak})});});});}
 var srt=function(x,y){return y.sc.total-x.sc.total||y.q-x.q;};pop.sort(srt);gen.sort(srt);
 var c1={},c2={},res=pop.slice();gen.forEach(function(x){if((c1[x.ko[0]]||0)>=3||(c2[x.ko[1]]||0)>=3)return;c1[x.ko[0]]=(c1[x.ko[0]]||0)+1;c2[x.ko[1]]=(c2[x.ko[1]]||0)+1;res.push(x);});
 return res.slice(0,limit||30);};
