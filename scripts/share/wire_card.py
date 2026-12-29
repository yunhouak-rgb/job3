import hashlib,shutil,re,os
R='/home/claude/work/job3-site/';src=open('/home/claude/work/share/share-card.js').read()
h=hashlib.md5(src.encode()).hexdigest()[:8]
import glob
for o in glob.glob(R+'assets/share-card.*.js'): os.remove(o)
open(R+f'assets/share-card.{h}.js','w').write(src)
TAG=f'<script src="/assets/share-card.{h}.js" defer></script>'
def ed(f,reps):
    p=R+f;s=open(p,encoding='utf-8').read()
    if 'assets/share-card.' in s:
        s=re.sub(r'<script src="/assets/share-card\.\w+\.js" defer></script>',TAG,s)
    else:
        for a,b in reps:
            assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
        i=s.rindex('</body>');s=s[:i]+TAG+'\n'+s[i:]
    open(p,'w',encoding='utf-8').write(s);print(f)
quiz=lambda name,path,tool:("jbCard({tool:'"+tool+"',path:'"+path+"',kicker:'"+name+" '+currentCat+' '+total+'문제',big:score===total?total+'개 모두 맞혔어요':total+'개 중 '+score+'개 맞혔어요',"
 "viz:{t:'grid',d:problems.map(function(p,i){return answers[i]===p.answer;})},cta:'너는 몇 개 맞힐까?',text:'"+name+" '+currentCat+' '+total+'문제 중 '+score+'개 맞혔습니다. 무료로 풀고 점수 비교해 보세요.'});")
s=open(R+'aptitude.html').read()
ed('aptitude.html',[("jbShare('인적성 '+currentCat+' '+total+'문제 중 '+score+'개 맞혔습니다. 무료로 풀어 보고 점수 비교해 보세요.',null,'aptitude');",quiz('인적성','/aptitude','aptitude')),("sb.textContent='결과 공유하기'","sb.textContent='결과 카드로 겨루기'")])
ed('ncs.html',[("document.getElementById('resultBox').classList.add('show');","var sb=document.getElementById('ncsCard');if(!sb){sb=document.createElement('button');sb.id='ncsCard';sb.type='button';sb.className='btn';sb.style.cssText='margin:0 8px 0 0;background:rgba(255,255,255,.14);color:#fff;font-weight:700;border:none;padding:12px 20px;border-radius:99px';sb.textContent='결과 카드로 겨루기';document.getElementById('resultMsg').insertAdjacentElement('afterend',sb);}\n  sb.onclick=function(){"+quiz('NCS','/ncs','ncs')+"};\n  document.getElementById('resultBox').classList.add('show');")])
ed('gsat.html',[('<button class="pl pl--g" type="button" id="gsAgain">다시 풀기</button>','<button class="pl pl--g" type="button" id="gsCard">결과 카드로 겨루기</button><button class="pl pl--g" type="button" id="gsAgain">다시 풀기</button>'),
 ("$('gsRes').hidden=false;$('gsBuy')","$('gsRes').hidden=false;$('gsCard').onclick=function(){var g=[];src.forEach(function(x,i){if(secs.indexOf(x.dataset.s)>=0)g.push(ans[i]===+x.dataset.a);});jbCard({tool:'gsat',path:'/gsat',kicker:'GSAT 모의고사 '+(secs.length>1?'':secs[0]+' ')+n+'문항',big:ok===n?n+'개 모두 맞혔어요':n+'개 중 '+ok+'개 맞혔어요',line:'한 문항에 평균 '+Math.round(sum/n)+'초',viz:{t:'grid',d:g},cta:'너는 몇 개 맞힐까?',text:'GSAT 모의고사 '+n+'문항 중 '+ok+'개 맞혔습니다. 무료로 풀고 점수 비교해 보세요.'});};$('gsBuy')")])
ed('diagnosis.html',[('<div class="share-buttons">\n                    <button onclick="shareKakao()"','<div class="share-buttons">\n                    <button type="button" class="share-btn" style="background:#2f54d8;color:#fff" onclick="dxCard()">결과 카드 만들기</button>\n                    <button onclick="shareKakao()"'),
 ("            document.querySelector('#recommendation .analysis-text').textContent = DX_G[grade][1];","            document.querySelector('#recommendation .analysis-text').textContent = DX_G[grade][1];\n            window.dxCard = function() { jbCard({ tool: 'diagnosis', path: '/diagnosis', kicker: '취업 준비 진단 40문항', big: gap < 10 ? '다섯 영역이 고르게 왔어요' : '내 강점은 ' + DX_AREA[hi], line: '다음에 채울 곳은 ' + DX_AREA[lo] + '입니다', viz: { t: 'bars', d: pct.map(function(v, i) { return [DX_AREA[i], v]; }), hi: gap < 10 ? -1 : hi, max: 100 }, cta: '너는 뭐가 제일 강할까?', text: '취업 준비 진단을 해 봤습니다. ' + (gap < 10 ? '다섯 영역이 고르게 나왔어요.' : '가장 강한 곳은 ' + DX_AREA[hi] + '입니다.') }); };")])
ed('worker-type.html',[('<button onclick="shareNative()">공유하기</button>','<button onclick="wtCard()">결과 카드 만들기</button>'),
 ("function shareNative(){","function wtCard(){var t=T[myType];jbCard({tool:'worker-type',path:'/worker-type',kicker:'나의 직장 본캐는',big:t.n,line:t.id.split('. ')[0],size:140,viz:{t:'image',src:IMG[myType]},cta:'너의 직장 본캐는?',text:'나의 직장 본캐는 '+t.n+'. 너의 직장 본캐는?'});}\nfunction shareNative(){")])
ed('tools/career-interest-test.html',[("onclick=\"jbShare(\\'나의 직업흥미 코드는 '+a+b+' ('+TYPES[a][0]+' + '+TYPES[b][0]+'). 36문항 무료 직업적성테스트로 확인해 보세요.\\',null,\\'career-interest-test\\')\">결과 공유하기</button>'","onclick=\"ciCard()\">결과 카드 만들기</button>'"),
 ('background:#fee500;color:#191919;font-weight:800;border:none','background:#2f54d8;color:#fff;font-weight:700;border:none'),
 (" d('ptRes').innerHTML=h;"," window.ciCard=function(){jbCard({tool:'career-interest-test',path:'/tools/career-interest-test',kicker:'나의 직업흥미 코드 '+a+b,big:TYPES[a][0]+' + '+TYPES[b][0],line:TYPES[a][1],viz:{t:'hexa',d:HEX.split('').map(function(k){return [TYPES[k][0],(sc[k]-6)/24];}),hi:[HEX.indexOf(a),HEX.indexOf(b)]},cta:'너는 어떤 유형일까?',text:'나의 직업흥미 코드는 '+a+b+' ('+TYPES[a][0]+' + '+TYPES[b][0]+'). 36문항 무료 테스트로 확인해 보세요.'});};\n d('ptRes').innerHTML=h;")])
ed('tools/job-saju.html',[("<div class=\"sjn\"><button type=\"button\" onclick=\"shareUnlock()\">공유하기</button>","<div class=\"sjn\"><button type=\"button\" onclick=\"sjCard()\">결과 카드 만들기</button>"),
 ("  out.innerHTML=html;\n","  out.innerHTML=html;\n  var un=isUnlocked(),c=Math.floor(st/2),bm=bestIx>=0?rows[bestIx][0]:null;\n  window.sjCard=function(){var see=function(ix){return un||open(ix);};jbCard({tool:'job-saju',path:'/tools/job-saju',kicker:'2027 합격 달력',big:bm?'내 합격운 달은 '+bm[1]+'월':'나의 2027 합격 달력',line:gzName+', '+ACOL[c]+' '+ANI[br][1],viz:{t:'months',d:rows.map(function(x,ix){return [x[0][1],see(ix)?TG[x[1]][1][2]:null];})},cta:'너는 몇 월이 강해?',foot:'재미로 보는 콘텐츠',note:'생일은 카드에 들어가지 않습니다.',text:'2027년 합격 달력을 봤어요. '+(bm?'합격운이 강한 달은 '+bm[1]+'월! ':'')+'너는 몇 월이 강해?',done:un?null:sjShared});};\n"),
 ("function shareUnlock(){","function sjShared(){try{if(localStorage.getItem('sj-shared')==='1')return;localStorage.setItem('sj-shared','1');}catch(e){} ev('saju_share_unlock'); calc();}\nfunction shareUnlock(){")])
print(h)
