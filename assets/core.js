/* 운세보는 호랭이 공통 엔진 — 일주 계산(기준일 2000-01-01 = 무오, 검증값 2024-01-01 갑자) */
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
// 띠: 그해 입춘 날짜 기준 (입춘 당일은 새해 띠, 시각에 따라 다를 수 있음)
MG.IPC=[1929,'445544554455445544554455444544454445444544454445444544454444444444444444444444444444444444443444344434443444344434443444344'];
MG.zodiac=function(y,m,d){var zy=y,ip=+(MG.IPC[1][y-MG.IPC[0]]||4);if(m===1||(m===2&&d<ip))zy--;return((zy-4)%12+12)%12;};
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
// 생년월일 숫자 8자리 입력 (달력에서 연도를 찾아 넘길 필요 없이 19900515)
MG.numBirth=function(el){var W=HTMLInputElement.prototype,D=Object.getOwnPropertyDescriptor(W,'value'),t=document.createElement('input');
 t.type='text';t.inputMode='numeric';t.autocomplete='bday';t.className=el.className;t.id=el.id+'T';t.maxLength=10;t.placeholder='예) 19900515';t.setAttribute('aria-label','생년월일 8자리');
 var fmt=function(s){return s.slice(0,4)+(s.length>4?'.'+s.slice(4,6):'')+(s.length>6?'.'+s.slice(6,8):'');};
 var ok=function(s){if(s.length!==8)return'';var y=+s.slice(0,4),m=+s.slice(4,6),d=+s.slice(6),x=new Date(Date.UTC(y,m-1,d));if(y<1920||x.getUTCMonth()!==m-1||x.getUTCDate()!==d)return'';var iso=s.slice(0,4)+'-'+s.slice(4,6)+'-'+s.slice(6);return el.max&&iso>el.max?'':iso;};
 var set=function(s,ch){var v=ok(s),o=D.get.call(el);D.set.call(el,v);t.classList.toggle('bad',s.length===8&&!v);if(ch&&v&&v!==o)el.dispatchEvent(new Event('change',{bubbles:true}));};
 t.addEventListener('input',function(){var s=t.value.replace(/\D/g,'').slice(0,8);t.value=fmt(s);set(s,true);});
 t.addEventListener('blur',function(){var s=t.value.replace(/\D/g,'');if(s.length===6){s=(+s.slice(0,2)>new Date().getFullYear()%100?'19':'20')+s;if(ok(s)){t.value=fmt(s);set(s,true);}}});
 t.addEventListener('focus',function(){if(!MG._bi){MG._bi=1;MG.ev('mg_birth_focus',{p:location.pathname});}});
 t.addEventListener('keydown',function(e){if(e.key==='Enter'){t.blur();var c=el.closest('.card'),b=c&&c.querySelector('button.btn');if(b)b.click();}});
 Object.defineProperty(el,'value',{configurable:true,get:function(){return D.get.call(el);},set:function(v){D.set.call(el,v);t.value=fmt((D.get.call(el)||'').replace(/\D/g,''));t.classList.remove('bad');}});
 var l=document.querySelector('label[for="'+el.id+'"]');if(l)l.htmlFor=t.id;
 t.value=fmt((D.get.call(el)||'').replace(/\D/g,''));el.type='hidden'===el.type?el.type:'date';el.style.display='none';el.tabIndex=-1;el.parentNode.insertBefore(t,el);};
document.addEventListener('DOMContentLoaded',function(){if(document.documentElement.lang!=='ko')return;document.querySelectorAll('input[type=date][min="1920-01-01"]').forEach(function(e){try{MG.numBirth(e);}catch(x){}});});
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
MG.ilju=function(st,br){return st===2&&br===8?'병신(丙申)일주':MG.S[st]+MG.B[br]+'일주';};
MG.animal=function(st,br){return MG.ACOL[MG.el(st)]+' '+MG.ANI[br][1];};
// 오늘 날짜(한국 시간)
MG.todayKST=function(){var n=new Date(Date.now()+9*3600000);return[n.getUTCFullYear(),n.getUTCMonth()+1,n.getUTCDate()];};
document.addEventListener('DOMContentLoaded',function(){
 var p=location.pathname.replace(/\.html$/,'').replace(/\/$/,'')||'/';
 document.querySelectorAll('nav.menu a,html:not([lang=ko]) .tabbar a').forEach(function(a){var h=a.getAttribute('href').replace(/\/$/,'')||'/';if(h===p||(h!=='/'&&p.indexOf(h)===0))a.classList.add('on');});
});

/* ===== 판매 시스템 ===== */
MG.P={
 ny27:{n:'2027 신년운세 12개월 리포트',s:'2027 신년운세',img:'p-ny27',price:4900,url:'https://www.latpeed.com/products/LmLXq',h:['236694ae69a89b01a41960dd8402aa8f71b22fbe442836e7012d16775a888d86','a03d37f6b920a15ac847a468d17584aad3535cb60c5ce03aaf1dc8b6e4acd0af','22d168af30c69015e007730a0aa4496c6ec19e2059e345584090f706430c56df'],page:'/2027'},
 love27:{n:'2027 연애·결혼운 리포트',s:'연애·결혼운',img:'p-love',price:4900,url:'https://www.latpeed.com/products/Bi2UF',h:['2725c621e2dc61614be9e7e6ecc5333aff11eb6dbe49eea6d7aaec1cb51c1d50'],page:'/love'},
 gh:{n:'궁합 상세 리포트',s:'궁합 상세',img:'p-gh',price:4900,url:'https://www.latpeed.com/products/A5j7S',h:['ef8015010043b6a748e5e7159a693c36a42eb9d5d6c6771119d8af465bb2e83e'],page:'/gunghap'},
 bj:{n:'사주 맞춤 행운 부적 (고화질)',s:'맞춤 부적',img:'tg-bag',price:2900,url:'https://www.latpeed.com/products/OLiRk',h:['0f6195d04ac4866fcb91f36a266470cf0179ce457207558545b2b086c8f0e427'],page:'/bujeok'},
 gm:{n:'사주 맞춤 개명 이름 후보 리포트',s:'개명 이름 후보',img:'tg-up',price:9900,url:'https://www.latpeed.com/products/pN3Zb',h:['8ca43f36c5e4281d4694b838ce860803a4c43b30744e7df2373eb1147aba46a8'],page:'/gaemyeong'},
 nm:{n:'사주 맞춤 아기 이름 후보 리포트',s:'아기 이름 후보',img:'tg-up',price:9900,url:'https://www.latpeed.com/products/BhH_V',h:['fac217301d18893a253cbd40cbec0b43f5ae828d30604848e9aa4fc45a078510'],page:'/naming'},
 ny27s:{n:'2027 내 운 한 장 요약 카드',s:'2027 요약 카드',img:'p-ny27',price:1900,url:'https://www.latpeed.com/products/312Qe',h:['803bfbd00e0ddcb3f983a336c8442678cce0be6415278de6a3558e02532af6c9'],page:'/2027'},
 fam:{n:'2027 가족 신년운세 리포트 (6명까지)',s:'가족 신년운세',img:'tg-read',price:9900,url:'https://www.latpeed.com/products/rLWSZ',h:['b00eb4813ab05ffcc4a9953dbf30a5af89163774d448c49b8f5f05bb7738fffb'],page:'/family'},
 det:{n:'2027 상세 사주 리포트',s:'상세 사주',img:'tg-read',price:19900,url:'https://www.latpeed.com/products/lbxuM',h:[]},
 gd:{n:'2027 내 좋은 날 찾기',s:'좋은 날 찾기',img:'tg-up',price:9900,url:'https://www.latpeed.com/products/5MhqU',h:['c95335ba7ddd2691d88908434331a36e45b823c68a3735b784b4153d43dedf85','22d168af30c69015e007730a0aa4496c6ec19e2059e345584090f706430c56df'],page:'/good-day'},
 dw:{n:'내 인생 대운표',s:'대운표',img:'tg-read',price:6900,url:'https://www.latpeed.com/products/lkcjd',h:['07a1bdba1d4807a734e24cf4930882ff099879e2ac644da5a6a9ed5120141375','22d168af30c69015e007730a0aa4496c6ec19e2059e345584090f706430c56df'],page:'/daeun'},
 pkg:{n:'올인원 3종 패키지',s:'3종 패키지',img:'tg-bag',price:9900,url:'https://www.latpeed.com/products/pzrHX',h:['8b2448e9b7489829be6a05108f3a55af515a911ad0bdd40f344a675befaeb2f9']}
};
MG.won=function(n){return n.toLocaleString('ko-KR')+'원';};
MG.unlocked=function(k){var v=MG.load('mg-u-'+k);if(v&&(MG.P[k].h.indexOf(v)>=0||(['ny27','love27','gh','pkg'].indexOf(k)>=0&&MG.P.pkg.h.indexOf(v)>=0)))return true;if(k==='ny27'&&MG.P.ny27.h.indexOf(MG.load('nf27-unlock'))>=0)return true;if(k==='ny27s'&&MG.unlocked('ny27'))return true;if(k==='ny27'&&MG.unlocked('fam'))return true;return false;};
MG.applyCode=async function(raw){var c=(raw||'').trim().toUpperCase();if(!c)return[];var h=await MG.hash(c),got=[];
 if(MG.P.pkg.h.indexOf(h)>=0){['ny27','love27','gh','pkg'].forEach(function(k){MG.save('mg-u-'+k,h);});got=['pkg'];}
 else Object.keys(MG.P).forEach(function(k){if(MG.P[k].h.indexOf(h)>=0){MG.save('mg-u-'+k,h);got.push(k);if(k==='ny27')MG.save('nf27-unlock',h);}});
 if(got.length)MG.save('mg-raw',c);
 if(got.length)MG.ev('mg_unlock',{p:got.join(',')});return got;};
MG.codeFromUrl=async function(){var q=new URLSearchParams(location.search).get('code');if(q){var g=await MG.applyCode(q);if(g.length&&/[?&]d=1/.test(location.search))MG.save('mg-det','1');if(g.length){history.replaceState(null,'',location.pathname);MG.opened(g);return true;}}var o=null;try{o=sessionStorage.getItem('mg-open');sessionStorage.removeItem('mg-open');}catch(e){}if(o){MG.opened(o.split(','));return true;}return false;};
/* 결제 링크·이용 코드로 열렸을 때 안내 */
MG.opened=function(g){var m=document.querySelector('main');if(!m||MG.$('mgopen'))return;var n=g.map(function(k){return MG.P[k].n;}).join(', '),b=document.createElement('section');b.id='mgopen';b.className='card center';b.setAttribute('role','status');b.innerHTML='<b style="font-size:1.2rem">✅ 구매한 상품이 열렸어요</b><p style="margin:6px 0 0"><b>'+n+'</b><br>코드를 따로 넣을 필요 없어요. 생일을 넣으면 결과가 바로 나와요.</p>'+(MG.load('mg-det')?'<p><b>상세 사주 리포트는 3일 안에 이메일로 보내 드려요.</b><br>기다리는 동안 아래 세 가지를 먼저 보세요.</p><p><a class="btn ghost" href="/2027">12개월 운세</a> <a class="btn ghost" href="/daeun">내 대운표</a> <a class="btn ghost" href="/good-day">좋은 날 찾기</a></p>':'')+'<p class="note">다른 휴대폰이나 PC에서는 결제 후 받은 링크를 다시 열어 주세요.</p>';m.insertBefore(b,m.firstChild);};
MG.img=function(n,cls,alt){return '<img src="/img/'+n+'.webp?v5" alt="'+(alt||'')+'" class="'+(cls||'')+'" loading="lazy" decoding="async">';};
// 결제 박스: k=상품키, o={title, items:[...], note, seasonal}
MG.payBox=function(k,o){var p=MG.P[k],others=['ny27','love27','gh'].filter(function(x){return x!==k;}),reserved=MG.load('mg-res-'+k);
 var btn=p.url?'<a class="btn gold w" href="'+p.url+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\''+k+'\'})">'+(o.cta||'전체 열기')+' →</a><div class="trust"><span>✓ 가입 없이 결제</span><span>✓ 결제 즉시 전용 링크 전달</span><span>1회 결제 '+MG.won(p.price)+'</span></div>'
  :(reserved?'<div class="btn ghost w" aria-disabled="true">출시 알림 신청 완료 💌</div>':'<button class="btn gold w" onclick="MG.reserve(\''+k+'\')">'+(o.cta||'전체 열기')+' — 사전 예약</button><div class="trust"><span>곧 출시 · 출시가 '+MG.won(p.price)+'</span><span>지금은 결제 없이 예약만 받아요</span></div>');
 var pk=MG.P.pkg,sum=MG.P.ny27.price+MG.P.love27.price+MG.P.gh.price;
 return '<div class="pay" id="pay"><div class="pay-top">'+MG.img(p.img,'pay-img',p.n)+'<div><small class="pay-kicker">'+(o.kicker||'호랭이 리포트')+'</small><h3>'+o.title+'</h3></div></div>'
  +'<ul class="pay-list">'+o.items.map(function(t){return '<li>'+t+'</li>';}).join('')+'</ul>'
  +(o.seasonal?'<p class="pay-season">⏰ '+o.seasonal+'</p>':'')
  +btn+'<div id="res-'+k+'"></div>'
  +(k==='fam'||k==='gd'||k==='dw'?'':'<a class="bundle" href="/shop" onclick="MG.ev(\'mg_bundle_click\',{from:\''+k+'\'})">'+MG.img('tg-bag','',' ')+'<span><b>3종 한 번에 '+MG.won(pk.price)+'</b><small>신년운세+연애·결혼운+궁합 상세 · 따로 사면 '+MG.won(sum)+'</small></span><i>›</i></a>')
  +'<details class="codebox"><summary>이미 구매했어요 (이용 코드 입력)</summary><div class="row"><input class="in" id="code-'+k+'" placeholder="이용 코드" style="flex:1"><button class="btn" onclick="MG.codeBtn(\''+k+'\')">열기</button></div><div class="note" id="cmsg-'+k+'"></div></details>'
  +'<p class="note">재미로 보는 콘텐츠예요. 디지털 콘텐츠 특성상 이용 코드를 확인한 뒤에는 청약철회가 제한될 수 있어요.</p></div>';};
/* 가격 3단 비교 (신년운세 결제 화면) */
MG.tiers=function(o){var T=[['ny27s','요약 카드',['좋은 달·조심할 달 한 장','배경화면 저장']],['ny27','12개월 전체 리포트',['1~12월 직장·재물·연애·대인운','달마다 해볼 일·조심할 일','요약 카드 포함']],['fam','가족 리포트',['가족 6명 12개월 표 하나로','부모님께 보내는 선물 링크','개인 리포트 포함']]];
 var dd=MG.dIpchun(),h='<div class="pay" id="pay"><small class="pay-kicker">'+(o.kicker||'')+'</small><h3>'+o.title+'</h3>'+(o.seasonal?'<p class="pay-season" style="margin-top:8px">⏰ '+o.seasonal+(dd>0?' <b>입춘까지 D-'+dd+'</b>':'')+'</p>':'')+'<div class="tiers">';
 T.forEach(function(t){var p=MG.P[t[0]];if(!p||!p.url)return;var rec=t[0]==='ny27';h+='<div class="tier'+(rec?' rec':'')+'">'+(rec?'<span class="rb">추천</span>':'')+'<span class="nm">'+t[1]+'</span><span class="pr">'+MG.won(p.price)+'</span><ul>'+t[2].map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul><a class="btn '+(rec?'gold':'ghost')+' w" href="'+p.url+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\''+t[0]+'\',from:\''+(o.from||'')+'\'})">'+(rec?(o.cta||'전체 열기'):'선택')+'</a></div>';});
 h+='</div><div class="steps3"><div><b>1</b>네이버페이·카카오페이·카드</div><div><b>2</b>결제 후 전용 링크 열기</div><div><b>3</b>코드 입력 없이 바로 열림</div></div>'
  +'<details class="codebox"><summary>이미 구매했어요 (이용 코드 입력)</summary><div class="row"><input class="in" id="code-ny27" placeholder="이용 코드" style="flex:1"><button class="btn" onclick="MG.codeBtn(\'ny27\')">열기</button></div><div class="note" id="cmsg-ny27"></div></details>'
  +'<p class="note">1회 결제·자동 결제 없음. 재미로 보는 콘텐츠예요. 디지털 콘텐츠 특성상 이용 코드를 확인한 뒤에는 청약철회가 제한될 수 있어요.</p></div>'+MG.det(o.from||'');
 MG.ev('mg_tiers_view',{from:o.from||''});return h;};
MG.codeBtn=async function(k){var g=await MG.applyCode(MG.$('code-'+k).value);if(g.length){try{sessionStorage.setItem('mg-open',g.join(','));}catch(e){}location.reload();}else MG.$('cmsg-'+k).textContent='코드를 다시 확인해 주세요.';};
/* 무료 달이 끝나는 자리의 구매 안내 + 실제로 화면에 보였는지 집계 */
MG.mid=function(m){var b=function(k,t,d,g){var p=MG.P[k];return '<a class="btn '+g+' w" style="margin-top:8px" href="'+p.url+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\''+k+'\',from:\'mid\'})">'+t+' · '+MG.won(p.price)+'</a><p class="note center" style="margin:4px 0 0">'+d+'</p>';};
 return '<div id="mid" style="margin:14px 0;padding:16px;border:2px solid #e2c48e;border-radius:16px;background:#fff8e9"><b style="font-size:1.1rem">'+m+'월부터 이어서 볼까요?</b>'+b('ny27',m+'월~12월 바로 보기','결제하면 바로 열리고 PDF로 저장할 수 있어요','gold')+(MG.load('mg-det')?'':b('det','상세 사주','태어난 시간까지 넣어 작성해 3일 안에 이메일로 보내 드려요','ghost'))+'</div>';};
MG.seen=function(ids){if(!window.IntersectionObserver)return;var o=new IntersectionObserver(function(E){E.forEach(function(e){if(e.isIntersecting){o.unobserve(e.target);MG.ev('mg_seen_'+e.target.id);}});},{threshold:.4});ids.forEach(function(i){var e=MG.$(i);if(e)o.observe(e);});};
/* 상세 사주 리포트: 래피드 결제 설문으로 신청받아 이메일로 보냄 */
MG.det=function(from){var p=MG.P.det;if(document.documentElement.lang!=='ko'||MG.load('mg-det'))return '';MG.ev('mg_det_view',{from:from});
 return '<div class="card" id="det"><small class="pay-kicker">한 사람 것만 따로 작성</small><h3>'+p.n+'</h3><p>태어난 시간까지 넣어 사주 전체를 풀어 이메일로 보내 드려요.</p><ul class="pay-list"><li>타고난 성향과 2027년 총운</li><li>돈·일·가족 분야별 흐름</li><li>열두 달 상세 운세와 앞으로 10년 흐름</li><li>결제하면 바로 열림: 12개월 리포트, 좋은 날 찾기, 대운표 (따로 사면 '+MG.won(MG.P.ny27.price+MG.P.gd.price+MG.P.dw.price)+')</li></ul><a class="btn ghost w" style="margin-bottom:10px" href="/sample" onclick="MG.ev(\'mg_sample\',{from:\''+from+'\'})">견본 16쪽 먼저 보기</a><p><b>'+MG.won(p.price)+'</b> · 3일 안에 이메일로 PDF</p><a class="btn ghost w" href="'+p.url+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\'det\',from:\''+from+'\'})">신청하기</a><p class="note">AI로 초안을 쓰고 확인한 뒤 보내요. 재미로 보는 풀이예요.</p></div>';};
/* 결과 아래 다른 상품으로 잇기 */
MG.more=function(from,y){if(document.documentElement.lang!=='ko')return '';var c=function(h,i,t,d,k){return '<a class="card shop-card" href="'+h+'"'+(h[0]==='h'?' target="_blank" rel="noopener"':'')+' onclick="MG.ev(\'mg_more\',{p:\''+k+'\',from:\''+from+'\'})">'+MG.img(i)+'<span><b>'+t+'</b><small>'+d+'</small></span></a>';},h='<h3 style="margin:22px 0 0">이어서 볼 것</h3>';
 if(y===1967||y===1958)h+=c('https://cheotireum-baby.pages.dev/parents/','p-gh',(y===1967?'환갑':'칠순')+' 축하 영상, 옛 사진으로 만들기','사진 몇 장이면 끝. 만들어 보고 마음에 들 때만 결제해요','hwan');
 return h+(from==='dw'?'':c('/daeun','tg-read','내 인생 대운표','지나온 10년들은 무료. 앞으로 언제 힘이 실릴까요?','dw'))+(from==='gd'?'':c('/good-day','tg-up','이사·계약·개업 좋은 날','이번 달 좋은 날 3개와 피할 날을 무료로 봐요','gd'));};
MG.reserve=function(k){var p=MG.P[k];MG.ev('mg_reserve_open',{p:k});MG.$('res-'+k).innerHTML='<div class="fade" style="margin-top:10px;text-align:left"><p class="note" style="font-size:.88rem">'+p.n+'는 곧 출시돼요. 출시 가격은 <b>'+MG.won(p.price)+'</b>으로 준비 중이에요. 지금은 결제 없이 예약 의사만 받아요.</p><div class="row"><button class="btn" style="flex:1" onclick="MG.resY(\''+k+'\')">이 가격이면 볼래요</button><button class="btn ghost" style="flex:1" onclick="MG.resN(\''+k+'\')">지금은 괜찮아요</button></div></div>';};
MG.resY=function(k){MG.save('mg-res-'+k,'1');MG.ev('mg_reserve_yes',{p:k});MG.$('res-'+k).innerHTML='<p class="center note"><b>예약 고마워요!</b> 요금은 나가지 않았어요. 출시되면 이 화면에서 바로 열 수 있어요 💌</p>';};
MG.resN=function(k){MG.ev('mg_reserve_no',{p:k});MG.$('res-'+k).innerHTML='<p class="note">이유를 하나만 골라 주세요.</p><div class="row">'+['가격이 부담돼요','내용이 더 궁금해요','운세를 안 믿어요'].map(function(t,i){return '<button class="btn ghost" style="font-size:.9rem;padding:10px 14px" onclick="MG.ev(\'mg_reserve_reason\',{p:\''+k+'\',r:'+i+'});this.parentNode.innerHTML=\'<p class=note>의견 고마워요!</p>\'">'+t+'</button>';}).join('')+'</div>';};
// 구매 후 교차 판매
MG.crossSell=function(k){var rest=['ny27','love27','gh'].filter(function(x){return x!==k&&!MG.unlocked(x);});if(!rest.length)return '';
 return '<div class="card"><h3>💝 같이 보면 좋은 리포트</h3><div class="grid">'+rest.map(function(x){var p=MG.P[x];return '<a class="tile t-lav" href="'+p.page+'" onclick="MG.ev(\'mg_cross\',{from:\''+k+'\',to:\''+x+'\'})">'+MG.img(p.img,'tile-img')+'<b>'+p.s+'</b><small>'+MG.won(p.price)+'</small></a>';}).join('')+'</div></div>';};
MG.sticky=function(label){var s=MG.$('sticky');if(!s){s=document.createElement('div');s.id='sticky';document.body.appendChild(s);}s.innerHTML='<a class="btn gold" href="#pay" onclick="MG.ev(\'mg_sticky\')">'+label+'</a>';s.style.display='block';};
MG.unsticky=function(){var s=MG.$('sticky');if(s)s.style.display='none';};
/* 연애·관계 공통 규칙 */
MG.PEACH=function(b){return [9,6,3,0][[[8,0,4],[5,9,1],[2,6,10],[11,3,7]].findIndex(function(g){return g.indexOf(b)>=0;})];};
MG.LIUHE=[[0,1],[2,11],[3,10],[4,9],[5,8],[6,7]];MG.WONJIN=[[0,7],[1,6],[2,9],[3,8],[4,11],[5,10]];MG.SANHE=[[8,0,4],[11,3,7],[2,6,10],[5,9,1]];
MG.pair=function(L,a,b){return L.some(function(x){return(x[0]===a&&x[1]===b)||(x[0]===b&&x[1]===a);});};
MG.brRel=function(a,b){if(a===b)return'same';if(MG.pair(MG.LIUHE,a,b))return'liuhe';if((a+6)%12===b)return'chung';if(MG.pair(MG.WONJIN,a,b))return'wonjin';if(MG.SANHE.some(function(g){return g.indexOf(a)>=0&&g.indexOf(b)>=0;}))return'sanhe';return'none';};
MG.M27=[[1,7,1],[2,8,2],[3,9,3],[4,0,4],[5,1,5],[6,2,6],[7,3,7],[8,4,8],[9,5,9],[10,6,10],[11,7,11],[12,8,0]];
MG.stars=function(n){return '★★★★★'.slice(0,n)+'☆☆☆☆☆'.slice(0,5-n);};

/* 2027 월별 축 점수 [직장,재물,연애,대인] (신년운세와 같은 기준) */
MG.TGS={jeonggwan:[5,3,4,4],pyeongwan:[3,2,3,2],jeongjae:[3,5,3,3],pyeonjae:[4,5,4,4],siksin:[4,4,4,4],sanggwan:[3,3,4,2],jeongin:[3,3,3,5],pyeonin:[2,2,2,3],bigyeon:[3,2,3,4],geopjae:[2,1,2,2]};
MG.goodMonths=function(st,ax){var r=MG.M27.map(function(m){var v=MG.TGS[MG.ten(st,m[1])];return[m[0],ax<0?v.reduce(function(a,b){return a+b;},0):v[ax]];});var th=ax<0?16:4;return r.filter(function(x){return x[1]>=th;}).sort(function(a,b){return b[1]-a[1];}).slice(0,3).map(function(x){return x[0];}).sort(function(a,b){return a-b;});};
/* ===== 레퍼럴: 결과 카드 이미지(스토리용 1080×1920) + 초대 선물 ===== */
MG.card=async function(o){/* o={img, kicker, title, sub, lines:[], path} */
 var W=1080,H=1920,cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');
 try{await document.fonts.load('80px Jua');}catch(e){}
 var g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#fbf1e2');g.addColorStop(.55,'#f3ece0');g.addColorStop(1,'#e6faf3');c.fillStyle=g;c.fillRect(0,0,W,H);
 c.fillStyle='rgba(255,255,255,.6)';for(var i=0;i<30;i++){c.beginPath();c.arc((i*397)%W,(i*613)%H,6+(i*7)%16,0,7);c.fill();}
 c.fillStyle='#fff';c.shadowColor='rgba(200,140,180,.25)';c.shadowBlur=40;var x=80,y=260,w=W-160,h=1300,r=60;
 c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.fill();c.shadowColor='transparent';
 c.textAlign='center';c.fillStyle='#c4472f';c.font='44px Jua';c.fillText(o.kicker||'운세보는 호랭이',W/2,200);
 if(o.img){try{var im=await new Promise(function(r,j){var a=new Image();a.onload=function(){r(a);};a.onerror=j;a.src=o.img;});c.drawImage(im,W/2-230,300,460,460);}catch(e){}}
 c.fillStyle='#2c3142';c.font='92px Jua';c.fillText(o.title,W/2,880);
 c.fillStyle='#7a7163';c.font='48px Jua';if(o.sub)c.fillText(o.sub,W/2,960);
 c.fillStyle='#2c3142';c.font='44px Jua';(o.lines||[]).slice(0,5).forEach(function(t,i){c.fillText(t,W/2,1080+i*78);});
 c.fillStyle='#c4472f';c.font='52px Jua';c.fillText(o.cta||'너도 해 봐! 👉',W/2,1690);
 c.fillStyle='#2c3142';c.font='46px Jua';c.fillText('unse.jobok.co.kr'+(o.path||''),W/2,1770);
 return cv;};
MG.shareCard=async function(o,text,url){MG.ev('mg_card',{k:o.path||''});var cv=await MG.card(o);
 cv.toBlob(function(b){var f=new File([b],'mongle-result.png',{type:'image/png'});
  if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],title:o.title,text:text+' '+url}).catch(function(){});}
  else{var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name;document.body.appendChild(a);a.click();a.remove();alert(o.saved||'결과 카드를 저장했어요. 인스타 스토리·카톡에 올려 보세요!');}},'image/png');};
MG.inviteToast=function(){if(document.documentElement.lang!=='ko')return;var q=new URLSearchParams(location.search);if(!(q.get('i')||q.get('gift')||q.get('from')||q.get('r')))return;
 if(MG.load('mg-invited'))return;MG.save('mg-invited','1');MG.save('nf27-shared','1');MG.ev('mg_invited_arrive',{p:location.pathname});
 var t=document.createElement('div');t.className='toast fade';t.innerHTML='🎁 <b>친구 초대 선물</b> — 2027 신년운세 <b>4월 풀이</b>가 무료로 열렸어요! <a href="/2027">보러 가기 →</a>';document.body.appendChild(t);setTimeout(function(){t.remove();},9000);};
/* 가족 리포트 선물 링크: /2027#g=<호칭·생일>.<확인값> — 그 생일의 신년운세만 열린다 */
MG.readGift=async function(){var m=location.hash.match(/^#g=([\w-]+)\.([0-9a-f]{16})$/);if(!m)return null;try{if((await MG.hash(m[1]+'|'+MG.P.fam.h[0])).slice(0,16)!==m[2])return null;var s=atob(m[1].replace(/-/g,'+').replace(/_/g,'/')),o=JSON.parse(new TextDecoder().decode(Uint8Array.from(s,function(c){return c.charCodeAt(0);})));return MG.parse(o.b)?{n:String(o.n||'').slice(0,6),b:o.b}:null;}catch(e){return null;}};
document.addEventListener('DOMContentLoaded',function(){try{MG.inviteToast();}catch(e){}});

/* 전체 메뉴(모바일·태블릿) */
MG.menu=function(o){var m=MG.$('allmenu'),b=document.querySelector('.mbtn');if(!m)return;var open=o===undefined?m.hidden:o;m.hidden=!open;document.documentElement.classList.toggle('mopen',open);if(b)b.setAttribute('aria-expanded',open);if(open){MG.ev('mg_menu_open',{p:location.pathname});var c=m.querySelector('.amh button');c&&c.focus();}else if(b)b.focus({preventScroll:true});};
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var m=MG.$('allmenu');if(m&&!m.hidden)MG.menu(false);else if(document.activeElement&&document.activeElement.closest('.gnb'))document.activeElement.blur();});
document.addEventListener('DOMContentLoaded',function(){var c=document.querySelector('.snb [aria-current]');if(c){var p=c.closest('.in');p.scrollLeft=c.offsetLeft-p.clientWidth/2+c.clientWidth/2;}});
/* 저장 창: 완성된 그림을 먼저 보여 주고 내려받는다. files=[{b:Blob,n:영문 파일명}], o={main:Blob+이름, title} */
MG.inapp=function(){return /KAKAOTALK|Instagram|FBAN|FBAV|NAVER\(inapp|Line\//i.test(navigator.userAgent);};
MG.dl=function(b,n){var ios=/iP(hone|ad|od)/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
 var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;a.rel='noopener';a.style.display='none';
 function go(){document.body.appendChild(a);a.click();setTimeout(function(){a.remove();},500);setTimeout(function(){URL.revokeObjectURL(a.href);},6e5);}
 if(ios&&navigator.canShare){var f=new File([b],n,{type:b.type});if(navigator.canShare({files:[f]})){navigator.share({files:[f]}).catch(function(e){if(e.name!=='AbortError')go();});return;}}go();};
MG.outUrl=function(){var c=MG.load('mg-raw'),p=location.pathname+(c?'?code='+encodeURIComponent(c):'');if(/KAKAOTALK/i.test(navigator.userAgent))return 'kakaotalk://web/openExternal?url='+encodeURIComponent(location.origin+p);if(/Android/i.test(navigator.userAgent))return 'intent://'+location.host+p+'#Intent;scheme=https;package=com.android.chrome;end';return '';};
MG.viewer=function(o){var old=MG.$('mgv');old&&old.remove();var d=document.createElement('div'),us=[],back=document.activeElement;d.id='mgv';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label',o.title);
 var m=o.main||o.files[0],inapp=MG.inapp(),out=inapp?MG.outUrl():'';
 d.innerHTML='<div class="mgv-h"><b>'+o.title+'</b><button type="button" class="mgv-x" aria-label="닫기">✕</button></div><div class="mgv-b"></div><div class="mgv-f">'+(inapp?'<p>지금 보는 앱 안에서는 파일 저장이 막힐 수 있어요.'+(out?'':' 오른쪽 위 메뉴에서 "다른 브라우저로 열기"를 눌러 주세요.')+'</p>'+(out?'<a class="btn gold w" href="'+out+'">인터넷 앱으로 열어서 저장하기</a>':''):'<button type="button" class="btn gold w" data-s>'+(o.btn||'저장하기')+'</button>')+'<button type="button" class="btn ghost w" data-k hidden>카톡 등으로 보내기</button><p class="note" role="status">'+(o.main?o.files.length+'쪽 전체가 파일 하나로 저장돼요. 필요한 쪽만 저장하려면 그림을 길게 누르세요.':'저장이 안 되면 그림을 길게 눌러 "이미지 저장"을 누르세요.')+'</p></div>';
 o.files.forEach(function(f,i){var u=URL.createObjectURL(f.b),g=new Image();us.push(u);g.src=u;g.alt=o.title+(o.files.length>1?' '+(i+1)+'쪽':'');d.querySelector('.mgv-b').appendChild(g);});
 function close(){d.remove();document.documentElement.classList.remove('mopen');us.forEach(function(u){URL.revokeObjectURL(u);});document.removeEventListener('keydown',esc);back&&back.focus&&back.focus({preventScroll:true});}function esc(e){if(e.key==='Escape')close();}
 d.querySelector('.mgv-x').onclick=close;document.addEventListener('keydown',esc);var s=d.querySelector('[data-s]');if(s)s.onclick=function(){MG.dl(m.b,m.n);MG.ev('mg_save',{k:m.n});d.querySelector('.note').textContent='저장했어요. 갤러리나 "내 파일 › 다운로드"에서 볼 수 있어요. 안 보이면 그림을 길게 눌러 저장하세요.';};
 try{var f=new File([m.b],m.n,{type:m.b.type}),k=d.querySelector('[data-k]');if(matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){k.hidden=false;k.onclick=function(){navigator.share({files:[f],title:o.title}).catch(function(){});};}}catch(e){}
 document.body.appendChild(d);document.documentElement.classList.add('mopen');d.querySelector('.mgv-x').focus({preventScroll:true});};
MG.saveImg=function(c,name,title){c.toBlob(function(b){MG.viewer({title:title||'그림 저장',files:[{b:b,n:name.replace(/[^\w.-]/g,'').replace(/\.png$/,'')+'.jpg'}]});},'image/jpeg',.92);};
/* 입춘(2027-02-04 10:46 KST)까지 남은 날 */
MG.dSeol=function(){var t=Date.UTC(2027,1,6,15,0),n=Date.now();return n<t?Math.ceil((t-n)/864e5):0;};
MG.seolTxt=function(){var d=MG.dSeol();return d>0?'설날까지 D-'+d:'';};
MG.seolCard=function(from,cls){var d=MG.dSeol();if(d<=0)return '';return '<a class="'+(cls||'card shop-card seolc')+'" href="/family?utm_source=site&utm_campaign=seol_'+from+'" onclick="MG.ev(\'mg_seol_click\',{f:\''+from+'\'})"><img src="/img/tg-bow.webp" alt="" loading="lazy"><span><b>설 선물로 부모님 2027 운세</b><small>가족 생일만 넣으면 1~3월 무료. 결제하면 부모님 폰에서 바로 열리는 12개월 운세 링크를 보낼 수 있어요</small><i class="sd">설날(2월 7일)까지 D-'+d+'</i></span></a>';};
MG.dIpchun=function(){var t=Date.UTC(2027,1,4,1,46),n=Date.now();return n<t?Math.ceil((t-n)/864e5):0;};
document.addEventListener('DOMContentLoaded',function(){var d=MG.dIpchun();document.querySelectorAll('.dip').forEach(function(e){if(d>0){e.textContent='입춘까지 D-'+d;e.hidden=false;}});document.querySelectorAll('[data-seol]').forEach(function(e){var h=MG.seolCard(e.getAttribute('data-seol'));if(h){e.innerHTML=h;e.hidden=false;}});document.querySelectorAll('.dseol').forEach(function(e){var t=MG.seolTxt();if(t){e.textContent=t;e.hidden=false;}});});
/* 직장운 → 좋은 취업의 취업 사주(실제 판매 상품)로 연결 */
MG.isAd=function(){try{var q=new URLSearchParams(location.search),m=(q.get('utm_medium')||'').toLowerCase();if(/^(paid|cpc|ad|ads|paid_social)$/.test(m))sessionStorage.setItem('mg-ad','1');return sessionStorage.getItem('mg-ad')==='1';}catch(e){return false;}};MG.isAd();
MG.xjob=function(n,from){if(MG.isAd())return '';return '<a class="xjob" href="https://jobok.co.kr/tools/job-saju?utm_source=unse&utm_medium=cross&utm_campaign='+from+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_cross_job\',{from:\''+from+'\'})"><b>취업·이직을 준비하고 있다면</b><span>'+(n?'직장운이 강한 달이 '+n+'개월 보여요. ':'')+'서류·면접에 힘이 실리는 달을 2027년 달별로 따로 볼 수 있어요.</span><i>취업 사주 무료로 보기 →</i></a>';};
