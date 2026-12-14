/* 몽글운세 공통 엔진 — 일주 계산(기준일 2000-01-01 = 무오, 검증값 2024-01-01 갑자) */
var MG={};
MG.S='갑을병정무기경신임계';MG.B='자축인묘진사오미신유술해';
MG.HS='甲乙丙丁戊己庚辛壬癸';MG.HB='子丑寅卯辰巳午未申酉戌亥';
MG.EL=['목','화','토','금','수'];MG.ELH=['木','火','土','金','水'];
MG.ELC=['#7fd9a0','#ff8f8f','#f2c46b','#c9c9d6','#7fb6ff'];
MG.ELCN=['초록','빨강','노랑','흰색·은색','파랑·검정'];
MG.ANI=[['🐭','쥐'],['🐮','소'],['🐯','호랑이'],['🐰','토끼'],['🐲','용'],['🐍','뱀'],['🐴','말'],['🐑','양'],['🐵','원숭이'],['🐔','닭'],['🐶','강아지'],['🐷','돼지']];
MG.ACOL=['푸른','붉은','노란','하얀','까만'];
MG.BEL=[4,2,0,0,2,1,1,2,3,3,2,4];// 지지 오행
MG.dayIdx=function(y,m,d,late){var n=Math.round((Date.UTC(y,m-1,d)-Date.UTC(2000,0,1))/86400000)+(late?1:0);return((54+n)%60+60)%60;};
MG.el=function(stem){return Math.floor(stem/2);};
MG.ten=function(ds,ms){var de=MG.el(ds),me=MG.el(ms),same=(ds%2)===(ms%2);
 if(de===me)return same?'bigyeon':'geopjae';
 if((de+1)%5===me)return same?'siksin':'sanggwan';
 if((de+2)%5===me)return same?'pyeonjae':'jeongjae';
 if((me+2)%5===de)return same?'pyeongwan':'jeonggwan';
 return same?'pyeonin':'jeongin';};
MG.TENK={bigyeon:'비견',geopjae:'겁재',siksin:'식신',sanggwan:'상관',pyeonjae:'편재',jeongjae:'정재',pyeongwan:'편관',jeonggwan:'정관',pyeonin:'편인',jeongin:'정인'};
// 띠: 입춘 기준 (2/2 이전 출생은 앞 해)
MG.zodiac=function(y,m,d){var zy=y;if(m===1||(m===2&&d<=2))zy--;return((zy-4)%12+12)%12;};
MG.parse=function(v){if(!v)return null;var p=v.split('-').map(Number);if(p.length!==3||!p[0]||p[0]<1900||p[0]>2030)return null;return p;};
MG.ev=function(n,p){try{if(typeof gtag!=='undefined')gtag('event',n,p||{});}catch(e){}};
MG.$=function(i){return document.getElementById(i);};
MG.save=function(k,v){try{localStorage.setItem(k,v);}catch(e){}};
MG.load=function(k){try{return localStorage.getItem(k);}catch(e){return null;}};
MG.hash=async function(s){var b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s));return Array.from(new Uint8Array(b)).map(function(x){return x.toString(16).padStart(2,'0');}).join('');};
MG.share=function(title,text,url,cb){var u=url||location.href;var data={title:title,text:text,url:u};
 if(navigator.share){navigator.share(data).then(function(){cb&&cb();}).catch(function(){});}
 else{try{navigator.clipboard.writeText(text+' '+u);}catch(e){}alert('링크를 복사했어요. 친구에게 붙여넣어 보내 주세요!');cb&&cb();}};
// 생일 기억하기 (다른 메뉴에서 다시 입력하지 않도록)
MG.rememberBirth=function(v,late){MG.save('mg-birth',v);MG.save('mg-late',late?'1':'0');};
MG.fillBirth=function(id,lateId){var v=MG.load('mg-birth');if(v&&MG.$(id)&&!MG.$(id).value)MG.$(id).value=v;if(lateId&&MG.$(lateId)&&MG.load('mg-late')==='1')MG.$(lateId).checked=true;return v;};
// 일간 10 성향
MG.DM=[
 {n:'갑목',h:'甲',img:'큰 나무',e:'🌳',k:['곧은 소신','리더십','추진력'],t:'한번 정하면 쭉 밀고 나가는 큰 나무 같은 사람이에요. 앞에서 길을 내는 걸 좋아하고, 굽히는 건 잘 못 해요. 인정받을 때 가장 크게 자라요.',love:'좋아하면 직진해요. 대신 자존심을 건드리면 금방 서운해해요.',job:'기획·리더·창업처럼 판을 짜는 일'},
 {n:'을목',h:'乙',img:'꽃과 덩굴',e:'🌷',k:['유연함','생활력','친화력'],t:'어디서든 뿌리를 내리는 덩굴 같은 사람이에요. 부드러워 보여도 끈질기고, 사람 사이를 잘 엮어요. 분위기를 읽는 감각이 뛰어나요.',love:'다정하고 세심해요. 상대에게 기대고 싶은 마음도 커요.',job:'디자인·서비스·관계를 다루는 일'},
 {n:'병화',h:'丙',img:'태양',e:'☀️',k:['밝음','표현력','열정'],t:'있는 것만으로 주변이 환해지는 태양 같은 사람이에요. 숨기는 게 서툴고 감정이 얼굴에 다 보여요. 무대가 주어지면 빛나요.',love:'표현이 확실하고 뒤끝이 없어요. 관심이 식으면 그것도 티가 나요.',job:'방송·영업·교육처럼 사람 앞에 서는 일'},
 {n:'정화',h:'丁',img:'촛불',e:'🕯️',k:['섬세함','따뜻함','집중력'],t:'은은하게 오래 타는 촛불 같은 사람이에요. 겉은 조용해도 속은 뜨겁고, 한 사람을 깊게 챙겨요. 예민한 만큼 눈치가 빨라요.',love:'한 사람에게 깊게 마음을 주는 편이에요. 작은 말에도 상처받기 쉬워요.',job:'연구·상담·콘텐츠처럼 깊이 파는 일'},
 {n:'무토',h:'戊',img:'큰 산',e:'⛰️',k:['듬직함','포용력','신뢰'],t:'흔들리지 않는 큰 산 같은 사람이에요. 말수는 적어도 믿음직하고, 사람들이 기대러 와요. 결정은 느리지만 한번 정하면 오래가요.',love:'표현은 서툴러도 행동으로 오래 지켜줘요.',job:'관리·부동산·조직 운영처럼 버팀목이 되는 일'},
 {n:'기토',h:'己',img:'논밭',e:'🌾',k:['실속','배려','꼼꼼함'],t:'무엇이든 길러내는 기름진 밭 같은 사람이에요. 현실 감각이 좋고 남을 잘 키워요. 걱정이 많은 편이라 미리 준비해 둬요.',love:'챙겨주는 걸로 사랑을 표현해요. 내 사람에겐 한없이 너그러워요.',job:'교육·HR·재무처럼 사람과 살림을 키우는 일'},
 {n:'경금',h:'庚',img:'바위와 쇠',e:'🪨',k:['결단력','의리','강인함'],t:'단단한 바위 같은 사람이에요. 옳고 그름이 분명하고 의리를 중요하게 여겨요. 말이 직설적이라 오해를 사기도 해요.',love:'확실한 걸 좋아해요. 애매한 관계는 참지 못해요.',job:'엔지니어·법·운동처럼 기준이 분명한 일'},
 {n:'신금',h:'辛',img:'보석',e:'💎',k:['예민한 감각','완벽주의','품격'],t:'반짝이는 보석 같은 사람이에요. 취향이 분명하고 작은 흠도 잘 보여요. 겉으로 쿨해 보여도 인정받고 싶은 마음이 커요.',love:'기준이 높아 쉽게 마음을 열지 않아요. 열면 오래 반짝여요.',job:'디자인·금융·전문직처럼 정교한 일'},
 {n:'임수',h:'壬',img:'바다',e:'🌊',k:['스케일','자유로움','지혜'],t:'넓은 바다 같은 사람이에요. 생각의 폭이 크고 어디로 튈지 몰라요. 갇히는 걸 싫어하고 큰 그림을 잘 봐요.',love:'자유를 존중해 주는 사람에게 빠져요. 구속하면 멀어져요.',job:'무역·기획·IT처럼 넓게 움직이는 일'},
 {n:'계수',h:'癸',img:'비와 이슬',e:'💧',k:['직관','공감','상상력'],t:'조용히 스며드는 이슬비 같은 사람이에요. 감수성이 풍부하고 남의 마음을 잘 알아채요. 혼자만의 시간이 꼭 필요해요.',love:'말하지 않아도 알아주는 사람을 원해요. 공감 한마디에 녹아요.',job:'예술·심리·기획처럼 감각을 쓰는 일'}
];
// 지지 12 (일지) 결
MG.BR=[
 '눈치가 빠르고 머리 회전이 좋아요. 밤에 아이디어가 많이 떠오르는 타입이에요.',
 '묵묵하게 끝까지 해내는 끈기가 있어요. 느려도 결국 도착해요.',
 '용감하고 자존심이 세요. 남 밑에 오래 있기보다 내 판을 원해요.',
 '부드럽고 귀여운 인상이지만 계산은 정확해요. 감각이 섬세해요.',
 '꿈이 크고 변화무쌍해요. 한 번에 확 뜨는 운이 있다고 봐요.',
 '조용히 관찰하다 한 번에 움직여요. 생각보다 승부욕이 강해요.',
 '에너지가 넘치고 자유로워요. 바쁘게 움직일 때 행복해요.',
 '순해 보여도 고집이 있어요. 마음이 여리고 정이 많아요.',
 '재주가 많고 손재주·말재주가 좋아요. 지루한 건 못 참아요.',
 '깔끔하고 기준이 분명해요. 외모와 말투에서 센스가 보여요.',
 '의리 있고 책임감이 강해요. 내 사람은 끝까지 지켜요.',
 '마음이 넓고 복이 많다고 봐요. 즐길 줄 알고 먹는 것도 좋아해요.'
];
MG.ilju=function(st,br){return MG.S[st]+MG.B[br]+'일주';};
MG.animal=function(st,br){return MG.ACOL[MG.el(st)]+' '+MG.ANI[br][1];};
// 오늘 날짜(한국 시간)
MG.todayKST=function(){var n=new Date(Date.now()+9*3600000);return[n.getUTCFullYear(),n.getUTCMonth()+1,n.getUTCDate()];};
document.addEventListener('DOMContentLoaded',function(){
 var p=location.pathname.replace(/\.html$/,'').replace(/\/$/,'')||'/';
 document.querySelectorAll('nav.menu a,.tabbar a').forEach(function(a){var h=a.getAttribute('href').replace(/\/$/,'')||'/';if(h===p||(h!=='/'&&p.indexOf(h)===0))a.classList.add('on');});
});
