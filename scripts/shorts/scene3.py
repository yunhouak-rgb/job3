from common import *
T,D,E=times('e3',[.2,.5,.3,.4,.45,.5,.25,.45,2.2])
pos=[(90,900),(400,900),(710,900),(90,1370),(400,1370),(710,1370)]
def card(i,x,y): return f'''<div class=abs id=c{i} style="left:{x}px;top:{y}px;width:280px;height:430px;background:#fff;border-radius:18px;box-shadow:0 16px 34px rgba(20,50,100,.22);text-align:center">
<svg style="margin-top:34px" width=170 height=190 viewBox="0 0 170 190"><rect width=170 height=190 rx=14 fill="#e6ebf2" id=cb{i} /><circle cx=85 cy=82 r=38 fill="#b9c3d0" id=ch{i} /><path d="M20 190 Q24 130 85 130 Q146 130 150 190Z" fill="#b9c3d0" id=cs{i} /></svg>
<div style="font-weight:800;font-size:30px;color:#7c8791;margin-top:10px">지원자 {i+1}</div><div class=pen id=t{i} style="left:0;width:280px;text-align:center;top:300px;font-size:74px"></div><div class=abs id=u{i} style="left:0;width:280px;top:78px;font-size:120px;font-weight:900;color:#d6452b;opacity:0">?</div></div>'''
body=''.join(card(i,*p) for i,p in enumerate(pos))+PEN+'''
<div class="abs ttl" id=ttl>면접관이<br><em>기억 못 하는</em><br>지원자</div>
<div class="abs bub dark" id=q style="top:150px"><small>면접관</small>마지막으로<br>하고 싶은 말 있나요?</div>
<div class="abs bub" id=a style="top:520px"><small>지원자</small><span id=at></span></div>
<div class="abs bub" id=r1 style="top:170px;font-size:56px"><small>1분 자기소개 첫 줄</small>저는 <mark style="background:#ffe08a">기록하는 사람</mark>입니다.</div>
<div class=abs id=ar style="left:470px;top:412px;font-size:110px;font-weight:900;line-height:1">↓</div>
<div class="abs bub" id=r2 style="top:560px;font-size:56px"><small>마지막 한마디</small><mark style="background:#ffe08a">같은 한 줄</mark> 다시 말하기</div>
<div class="abs bub" id=g style="top:170px;font-size:60px"><small>마지막 한마디</small><span id=gt></span></div>
<div class="abs cta" id=cta>내 한 줄은<br>무엇인가요?<p>막힌 질문 고치기는 프로필 링크에</p></div>'''
js='''
function seek(t){
 var o=1-eo(p(t,T[2]-.3,.22));sh($('ttl'),o,'translateY('+(-50*(1-o))+'px)');
 var EN=T[8]+D[8]+.2;
 sh($('q'),io(t,T[2]-.05,T[4]+D[4]+.1),'scale('+mix(.9,1,bk(p(t,T[2]-.05,.4)))+')');
 $('at').innerHTML=kar('뽑아 주시면 열심히 하겠습니다. 감사합니다.',p(t,T[3],D[3]*.95));sh($('a'),io(t,T[3]-.1,T[4]+D[4]+.1),'scale('+mix(.9,1,bk(p(t,T[3]-.1,.4)))+')');
 var a1=T[5]+D[5]*.36,a2=T[5]+D[5]*.66,z=T[6]-.32;
 sh($('r1'),io(t,a1,z),'scale('+mix(.9,1,bk(p(t,a1,.4)))+')');sh($('ar'),io(t,a2-.1,z),'translateY('+Math.sin(t*7)*8+'px)');sh($('r2'),io(t,a2,z),'scale('+mix(.9,1,bk(p(t,a2,.4)))+')');
 $('gt').innerHTML=mk('#ffe08a',eo(p(t,T[6]+D[6]*.8,.4)),kar('오늘 저를, 기록하는 사람이라고 소개했습니다.',p(t,T[6],D[6]*.95)))+'<br>'+kar('입사하면, 맡은 거래처 현황표부터 만들어 보여 드리겠습니다.',t<T[7]?-.01:p(t,T[7],D[7]*.95));
 sh($('g'),io(t,T[6]-.1,EN),'scale('+mix(.92,1,bk(p(t,T[6]-.1,.4)))+')');
 var act=0,X=930,Y=1840,R=30,ws=T[7]+D[7]*.55,wd=1.5;
 for(var i=0;i<6;i++){
  var s4=T[4]+D[4]*.05+i*.34,k=p(t,s4,.26),me=i===4,cd=$('c'+i),lab=$('t'+i),sw=0;
  if(me&&t>=T[6]){lab.textContent='기록하는 사람';lab.style.fontSize='66px';var kk=p(t,ws,wd);lab.style.clipPath='inset(-20px '+(100-kk*100)+'% -20px -6px)';lab.style.color='#23408e';if(t>ws-.3&&t<ws+wd+.1){act=1;X=pos[i][0]+10+260*kk;Y=pos[i][1]+300+62+Math.sin(t*46)*11;}}
  else{lab.textContent='감사합니다';lab.style.fontSize='74px';lab.style.color='#9aa3af';lab.style.clipPath='inset(-20px '+(100-k*100)+'% -20px -6px)';if(me){var er=1-p(t,T[6]-.3,.25);lab.style.opacity=er;}if(t>s4-.12&&t<s4+.28){act=1;X=pos[i][0]+30+220*k;Y=pos[i][1]+300+66+Math.sin(t*50)*9;}}
  if(me&&t>=T[6])lab.style.opacity=1;
  var hu=p(t,T[1]-.05+i*.05,.18)*(1-p(t,T[2]-.2,.2));$('u'+i).style.opacity=hu;$('u'+i).style.transform='scale('+mix(1.8,1,eo(hu))+')';
  if(t<T[2]&&t>T[1]-.05)sw=Math.sin(t*34+i)*2.2*(1-p(t,T[1]+.5,.4));
  var on=me?eo(p(t,T[7]+D[7]*.55,.6)):0,dim=me?0:eo(p(t,T[8]-.1,.6));
  if(me){$('cb4').setAttribute('fill',on>.5?'#ffd872':'#e6ebf2');$('ch4').setAttribute('fill',on>.5?'#ffe3c9':'#b9c3d0');$('cs4').setAttribute('fill',on>.5?'#23408e':'#b9c3d0');cd.style.zIndex=5;}
  var g8=me?eo(p(t,T[8]+.1,.5)):0,intro=t<.01?1:1;
  cd.style.opacity=1-dim*.72;cd.style.transform='translateY('+(-60*g8)+'px) rotate('+([-2,1.2,-1,1.6,-1.2,2][i]*(1-g8)+sw)+'deg) scale('+(1+.16*g8-.06*dim)+')';
 }
 if(t<T[2]){X=960;Y=1500+Math.sin(t*3)*20;R=34;}
 $('penv').style.zIndex=9;pen(X,Y,R,act?.62:.15);
 var c=bk(p(t,EN+.05,.4));sh($('cta'),cl(c*2),'translateY('+mix(60,0,c)+'px)');
}'''.replace('function seek','var pos=%s;function seek'%json.dumps(pos),1)
out('e3','radial-gradient(1200px 900px at 50% 20%,#b5d8f7,#7fb2e6)',body,js,T,D,E)
