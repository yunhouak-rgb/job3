from common import *
T,D,E=times('e2',[.35,.22,.18,.18,.35,.45,.45,.4,.3,.45,2.0])
face=lambda i,x,c,h:f'<div class=abs id=f{i} style="left:{x}px;top:455px;width:220px;text-align:center"><svg width=170 height=170 viewBox="0 0 170 170"><circle cx=85 cy=85 r=82 fill="{c}"/><circle cx=85 cy=92 r=46 fill="#ffe3c9"/>{h}<circle cx=69 cy=94 r=5 fill="#20222b"/><circle cx=101 cy=94 r=5 fill="#20222b"/><path d="M72 112 Q85 122 98 112" stroke="#20222b" stroke-width=5 fill=none stroke-linecap=round /></svg><div style="margin-top:12px;background:#fff;border-radius:20px;padding:12px 6px;font-weight:900;font-size:38px;letter-spacing:-.03em;box-shadow:0 10px 24px rgba(20,60,60,.16)">완벽주의</div></div>'
H=['<path d="M36 92 Q36 40 85 40 Q134 40 134 92 Q120 62 85 62 Q50 62 36 92Z" fill="#3a2a22"/>','<path d="M38 82 Q42 38 85 38 Q128 38 132 82 Q110 56 38 82Z" fill="#20222b"/>','<path d="M34 128 Q26 40 85 38 Q144 40 136 128 L124 128 Q130 70 85 64 Q40 70 46 128Z" fill="#6b3e26"/>','<path d="M38 84 Q50 34 98 40 Q132 46 132 84 Q104 70 90 58 Q70 76 38 84Z" fill="#4a4f5c"/>']
C=['#ffd872','#ff9e80','#b9a7f5','#8fd0ff']
body=f'''<div class="abs" id=paper style="left:100px;top:880px;width:880px;height:1010px;background:#fffdf6;border-radius:10px;box-shadow:0 30px 60px rgba(10,80,60,.28);transform:rotate(1.4deg)">
<div class=abs style="left:56px;top:46px;font-weight:800;font-size:40px">단점 질문, 오늘의 답변</div>'''+''.join(f'<div class=abs style="left:56px;right:56px;top:{y}px;height:2px;background:#e3dccb"></div>' for y in (126,330,534,738))+'''
<div class=pen id=n0 style="left:70px;top:160px;font-size:128px">완벽주의</div>
<svg class=abs id=ty style="left:520px;top:160px" width=300 height=150 fill=none stroke="#23408e" stroke-width=9 stroke-linecap=round><path id=k1 d="M30 28 L150 24"/><path id=k2 d="M92 26 L90 122"/><path id=k3 d="M92 74 L138 72"/><path id=k4 d="M50 70 L52 120"/></svg>
<div class=pen id=n1 style="left:70px;top:366px;font-size:118px;color:#d6452b">또 완벽주의…</div>
<div class=pen id=n2 style="left:70px;top:570px;font-size:112px">마감일부터 확인함 </div><svg class=abs id=ck style="left:690px;top:560px" width=130 height=130 fill=none stroke="#1f8a5b" stroke-width=14 stroke-linecap=round stroke-linejoin=round><path id=ckp d="M20 70 L52 104 L112 24"/></svg></div>'''+PEN+'''
<div class="abs ttl" id=ttl>제 단점은<br><em>완벽주의</em><br>입니다</div>
<div class="abs bub dark" id=q style="top:136px"><small>면접관</small>본인의 단점은 뭔가요?</div>'''+''.join(face(i,70+i*240,C[i],H[i]) for i in range(4))+'''
<div class="abs bub" id=m style="top:420px;font-size:66px;line-height:1.4"><span id=mt></span></div>
<div class="abs box" id=b1 style="top:400px"><i style="background:#7a5af0">1</i>단점</div><div class="abs box" id=b2 style="top:552px"><i style="background:#c2541f">2</i>불편했던 순간</div><div class="abs box" id=b3 style="top:704px"><i style="background:#1f8a5b">3</i>지금 쓰는 방법</div>
<div class="abs bub" id=a style="top:386px;font-size:54px"><small>지원자</small><span id=at></span></div>
<div class="abs cta" id=cta>내 단점은<br>어떻게<br>말하나요?<p>막힌 질문 고치기는 프로필 링크에</p></div>'''
js='''
['k1','k2','k3','k4','ckp'].forEach(i=>{var e=$(i),n=e.getTotalLength();e.style.strokeDasharray=n;e.__n=n;});
function seek(t){
 var o=1-eo(p(t,T[1]-.3,.22));sh($('ttl'),o,'translateY('+(-50*(1-o))+'px)');
 var EN=T[10]+D[10]+.15,qo=io(t,T[1]-.12,EN);sh($('q'),qo,'scale('+mix(.88,1,bk(p(t,T[1]-.12,.4)))+')');
 for(var i=0;i<4;i++){var k=bk(p(t,T[1+i]+.02,.32)),off=io(t,T[1+i]+.02,T[6]-.2);sh($('f'+i),off,'translateY('+mix(60,0,k)+'px) scale('+mix(.7,1,k)+') rotate('+(Math.sin(t*9+i)*2*(t>T[1+i]&&t<T[1+i]+D[1+i]?1:0))+'deg)');}
 var mo=io(t,T[6]-.05,T[7]-.2);var mk1=eo(p(t,T[6]+D[6]*.55,.5));$('mt').innerHTML=(t<T[6]+D[6]*.5)?'장점처럼 포장하는 자리가<br>아닙니다':mk('#ffe08a',mk1,'고치고 있는지')+'를<br>보는 자리입니다';sh($('m'),mo);
 [['b1',.42],['b2',.56],['b3',.76]].forEach(x=>{var s=T[7]+D[7]*x[1],k=bk(p(t,s,.4));sh($(x[0]),Math.min(cl(k*2),1-eo(p(t,T[8]-.3,.22))),'translateX('+mix(-90,0,k)+'px)');});
 var c1=eo(p(t,T[8]+D[8]*.42,.4)),c2=eo(p(t,T[8]+D[8]*.92,.4)),c3=eo(p(t,T[9]+D[9]*.9,.4)),k8=p(t,T[8],D[8]*.95),k9=p(t,T[9],D[9]*.95);
 $('at').innerHTML=mk('#ddd3ff',c1,kar('저는 부탁을 잘 거절하지 못합니다.',cl(k8/.47)))+'<br>'+mk('#ffdcc4',c2,kar('그러다 일정이 겹친 적이 있습니다.',cl((k8-.53)/.47)*1.0-(k8<.53?.01:0)))+'<br>'+mk('#c9efdc',c3,kar('지금은 답하기 전에, 마감일부터 확인합니다.',t<T[9]?-.01:k9));
 sh($('a'),io(t,T[8]-.1,EN),'scale('+mix(.92,1,bk(p(t,T[8]-.1,.4)))+')');
 // 종이
 var wr=[['n0',T[1]+.5,.75],['n1',T[5]+D[5]*.62,1.1],['n2',T[9]+D[9]*.45,1.5]],act=0,X=880,Y=1560,R=26;
 wr.forEach(w=>{var e=$(w[0]),k=p(t,w[1],w[2]);e.style.clipPath='inset(-20px '+(100-k*100)+'% -30px -10px)';if(t>w[1]-.25&&t<w[1]+w[2]+.05){act=1;X=100+e.offsetLeft+e.offsetWidth*k;Y=880+e.offsetTop+92+Math.sin(t*46)*14;}});
 [1,2,3,4].forEach(i=>{var e=$('k'+i),s=T[i]+(i==1?1.28:.28),k=p(t,s,.2);e.style.strokeDashoffset=e.__n*(1-k);e.style.opacity=k>0?1:0;if(t>s-.16&&t<s+.26){act=1;var q=e.getPointAtLength(e.__n*k);X=620+q.x;Y=1040+q.y;}});
 var ck=p(t,T[10]+.3,.35);$('ckp').style.strokeDashoffset=$('ckp').__n*(1-ck);$('ckp').style.opacity=ck>0?1:0;if(t>T[10]+.1&&t<T[10]+.75){act=1;var q=$('ckp').getPointAtLength($('ckp').__n*ck);X=790+q.x;Y=1440+q.y;}
 if(t<T[1]) {X=760;Y=1340+Math.max(0,Math.sin(t*8))*-24;}
 pen(X,Y,R+Math.sin(t*21)*(act?2:0),act?.6:.15);
 var c=bk(p(t,EN+.05,.4));sh($('cta'),cl(c*2),'translateY('+mix(60,0,c)+'px)');
}'''
out('e2','radial-gradient(1200px 900px at 50% 20%,#a6e5cb,#6cc7a2)',body,js,T,D,E)
