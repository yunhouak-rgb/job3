import json,base64
L=json.load(open('lines.json'))
gap=[.35,.45,.35,.25,.45,.4,.2,.45,.3,1.0]; t=.15; T=[]
for l,g in zip(L,gap): T.append(round(t,3)); t+=l['d']+g
END=round(t,2); json.dump({'T':T,'END':END,'D':[l['d'] for l in L]},open('time.json','w')); print(T,END)
import glob
f1=base64.b64encode(open(glob.glob('font/*/package/files/nanum-pen-script-korean-400-normal.woff2')[0],'rb').read()).decode()
f1b=base64.b64encode(open(glob.glob('font/*/package/files/nanum-pen-script-latin-400-normal.woff2')[0],'rb').read()).decode()
f2=base64.b64encode(open(glob.glob('font/*/package/dist/web/variable/woff2/PretendardVariable.woff2')[0],'rb').read()).decode()
html='''<!doctype html><meta charset=utf-8><style>
@font-face{font-family:Pen;src:url(data:font/woff2;base64,F1B)}@font-face{font-family:PenK;src:url(data:font/woff2;base64,F1)}@font-face{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,F2)}
*{box-sizing:border-box;margin:0;padding:0;word-break:keep-all}body{width:1080px;height:1920px;overflow:hidden;font-family:P;color:#20222b;background:#f3c14b}
.abs{position:absolute}#bg{inset:0;background:radial-gradient(1200px 900px at 50% 20%,#ffd872,#f0b93c)}
#cam{position:absolute;inset:0;transform-origin:50% 62%}
#paper{left:100px;top:880px;width:880px;height:1010px;background:#fffdf6;border-radius:10px;box-shadow:0 30px 60px rgba(110,70,0,.28);transform:rotate(-1.6deg);overflow:hidden}
#paper .h{position:absolute;left:56px;top:46px;font-weight:800;font-size:40px}#paper .n{position:absolute;right:56px;top:52px;font-size:28px;color:#8b8577;font-weight:600}
#paper .ln{position:absolute;left:56px;right:56px;height:2px;background:#e3dccb}
.pen{font-family:Pen,PenK;color:#23408e;position:absolute;white-space:nowrap;clip-path:inset(-20px 100% -20px 0)}
#penv{width:86px;height:560px;transform-origin:43px 556px}
.bub{left:70px;width:940px;border-radius:44px;padding:44px 52px;font-weight:800;line-height:1.42;letter-spacing:-.02em;box-shadow:0 18px 40px rgba(110,70,0,.18)}
#q{top:136px;background:#20222b;color:#fff;font-size:60px}#q small{display:block;font-size:30px;font-weight:700;color:#ffd872;margin-bottom:8px;letter-spacing:0}
#a{top:386px;background:#fff;font-size:58px}#a small{display:block;font-size:30px;font-weight:700;color:#8b8577;margin-bottom:8px;letter-spacing:0}
#ttl{left:70px;top:190px;width:940px;font-weight:900;font-size:132px;line-height:1.16;letter-spacing:-.045em}#ttl em{font-style:normal;background:#20222b;color:#ffd872;padding:0 22px;border-radius:18px;margin-left:-8px}
.w{transition:none}.slot{display:inline-block;color:#fff;background:#d6452b;border-radius:14px;padding:0 18px}
.box{width:940px;left:70px;background:#fff;border-radius:36px;padding:34px 46px;display:flex;align-items:center;gap:34px;font-size:62px;font-weight:900;letter-spacing:-.03em;box-shadow:0 18px 40px rgba(110,70,0,.18)}.box i{font-style:normal;flex:none;width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:52px}
#stamp{left:300px;top:380px;font-weight:900;font-size:76px;color:#d6452b;border:9px solid #d6452b;border-radius:20px;padding:14px 36px;letter-spacing:-.02em}
#cta{left:70px;top:210px;width:940px;text-align:left;font-weight:900;font-size:112px;line-height:1.2;letter-spacing:-.045em}#cta p{font-size:50px;font-weight:700;letter-spacing:-.02em;margin-top:34px;line-height:1.5}
#ai{left:74px;top:74px;font-size:25px;color:#6b4d0a;font-weight:600}
mark{background:none;color:inherit;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 6px;margin:0 -6px}
</style><div id=bg class=abs></div><div id=cam>
<div id=paper class=abs><div class=h>면접 평가표</div><div class=n>지원동기</div><div class=ln style="top:126px"></div><div class=ln style="top:270px"></div><div class=ln style="top:414px"></div><div class=ln style="top:558px"></div><div class=ln style="top:702px"></div><div class=ln style="top:846px"></div>
<div class=pen id=n1 style="left:70px;top:146px;font-size:106px">다음 날 납품, 알고 있음</div>
<div class=pen id=n2 style="left:70px;top:290px;font-size:106px">카페에서 직접 겪어 봄</div>
<div class=pen id=n3 style="left:70px;top:434px;font-size:112px;color:#d6452b">→ 더 물어보기!</div>
<div id=stamp class=abs>적을 게 없음</div></div>
<svg id=penv class=abs viewBox="0 0 86 560"><rect x="18" y="0" width="50" height="430" rx="16" fill="#23408e"/><rect x="18" y="330" width="50" height="70" fill="#1a3070"/><rect x="60" y="20" width="12" height="190" rx="6" fill="#dfe5f7"/><path d="M18 428 L68 428 L49 528 L37 528Z" fill="#dfe5f7"/><path d="M37 526 L49 526 L43 558Z" fill="#20222b"/></svg></div>
<div id=ttl class=abs>면접관이<br>아무것도<br><em>안 적는</em> 답변</div>
<div id=q class="abs bub"><small>면접관</small>왜 우리 회사에 지원했나요?</div>
<div id=a class="abs bub"><small>지원자</small><span id=at></span></div>
<div id=b0 class=abs style="left:70px;top:396px;font-size:84px;font-weight:900;letter-spacing:-.04em">딱 두 가지만 넣기</div>
<div id=b1 class="abs box" style="top:528px"><i style="background:#1f8a5b">1</i>이 회사가 하는 일 하나</div>
<div id=b2 class="abs box" style="top:716px"><i style="background:#c2541f">2</i>내가 해 본 일 하나</div>
<div id=cta class=abs>면접에서<br>막힌 질문,<br>고쳐 보세요<p>프로필 링크 → 면접 복기 테스트 (무료)</p></div>
<div id=ai class=abs>음성은 AI로 만들었습니다</div>
<script>
var T=TT,D=DD,END=EE,$=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),
p=(t,s,d)=>cl((t-s)/d),eo=x=>1-Math.pow(1-x,3),bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),mix=(a,b,k)=>a+(b-a)*k;
function sh(e,o,tr){e.style.opacity=o;e.style.visibility=o>0.001?'visible':'hidden';e.style.transform=tr||'none';}
var A1=['귀사의','비전에','공감했고,','함께','성장하고','싶어','지원했습니다.'],A2=[['이','회사는','작은','매장에도','다음','날','납품합니다.'],['저는','카페에서','일하며,','납품이','늦으면','어떤','일이','생기는지','겪어','봤습니다.']];
function kar(ws,k,mk){var n=ws.join('').length,c=0;return ws.map(w=>{var on=k*n>=c;c+=w.length;return '<span style="opacity:'+(on?1:.16)+'">'+w+'</span>';}).join(' ');}
function seek(t){
 var o0=1-eo(p(t,T[1]-.28,.24)); sh($('ttl'),o0,'translateY('+(-60*(1-o0))+'px)');
 var qi=bk(p(t,T[1]-.08,.42)),qo=1-eo(p(t,T[9]-.25,.22)); sh($('q'),Math.min(cl(qi*2),qo),'scale('+mix(.86,1,qi)+')');
 // 첫 답변 + 회사 이름 바꾸기
 var ai=bk(p(t,T[2]-.1,.4)),aout=1-eo(p(t,T[5]-.25,.22)),g=bk(p(t,T[6]-.1,.4)),go=1-eo(p(t,T[9]-.25,.22));
 if(t<T[5]){ if(t<T[3]+.55) $('at').innerHTML=kar(A1,p(t,T[2],D[2]*.93)); else {var nm=['A전자','B식품','C은행','D건설'],s=(t-T[3]-.55)/.52,i=Math.min(3,Math.floor(s)),f=eo(cl((s-i)*3.2)); $('at').innerHTML='<span class=slot style="transform:translateY('+((1-f)*-34)+'px) scale('+mix(.9,1,f)+')">'+nm[i]+'의</span> 비전에 공감했고, 함께 성장하고 싶어 지원했습니다.';}
  sh($('a'),Math.min(cl(ai*2),aout),'scale('+mix(.9,1,ai)+')'); }
 else { var k1=p(t,T[6],D[6]*.95),k2=p(t,T[7],D[7]*.95),m1=eo(p(t,T[6]+D[6]*.75,.4)),m2=eo(p(t,T[7]+D[7]*.8,.4));
  $('at').innerHTML='<mark style="background:linear-gradient(90deg,#c9efdc '+m1*100+'%,transparent '+m1*100+'%)">'+kar(A2[0],k1)+'</mark><br><mark style="background:linear-gradient(90deg,#ffdcc4 '+m2*100+'%,transparent '+m2*100+'%)">'+(t>T[7]-.1?kar(A2[1],k2):'<span style="opacity:.16">'+A2[1].join(' ')+'</span>')+'</mark>';
  sh($('a'),Math.min(cl(g*2),go),'scale('+mix(.9,1,g)+')'); }
 var bo=1-eo(p(t,T[6]-.35,.22)); [['b0',T[5]-.05],['b1',T[5]+D[5]*.40],['b2',T[5]+D[5]*.72]].forEach(x=>{var k=bk(p(t,x[1],.4));sh($(x[0]),Math.min(cl(k*2),bo),'translateX('+mix(-90,0,k)+'px)');});
 var st=p(t,T[4]+D[4]*.60,.2),so=1-eo(p(t,T[5]-.1,.25)); sh($('stamp'),Math.min(cl(st*3),so),'rotate(-9deg) scale('+mix(2.1,1,eo(st))+')');
 // 메모 쓰기: 답변을 들으며 적는다
 var w=[['n1',T[6]+D[6]*.55,2.1],['n2',T[7]+D[7]*.62,1.5],['n3',T[8]+1.55,1.0]],px=640,py=700,rot=24,act=0;
 w.forEach(x=>{var e=$(x[0]),k=p(t,x[1],x[2]);e.style.clipPath='inset(-20px '+(100-k*100)+'% -20px -10px)';if(t>=x[1]-.3&&t<x[1]+x[2]+.12){act=1;px=70+e.offsetWidth*k;py=e.offsetTop+84+Math.sin(t*46)*13;rot=26+Math.sin(t*23)*2;}});
 if(!act){ if(t<T[2]) {py=560+Math.max(0,Math.sin(t*7.5))*-26;px=560;} else if(t<T[4]){px=500+Math.sin(t*2)*60;py=260-34+Math.sin(t*3.1)*10;} else if(t<T[6]){px=760;py=880;rot=62*eo(p(t,T[4]+D[4]*.45,.3))+24;} else {px=780;py=560;}
  window.__l=window.__l||[px,py,rot]; }
 var L=window.__l||[px,py,rot],s=act?.62:.16; L=[mix(L[0],px,s),mix(L[1],py,s),mix(L[2],rot,s)];window.__l=L;
 $('penv').style.left=(100+L[0]-43)+'px';$('penv').style.top=(880+L[1]-556)+'px';$('penv').style.transform='rotate('+L[2]+'deg)';
 var z=mix(1.0,1.045,eo(p(t,T[4],.5))*(1-eo(p(t,T[5]-.2,.4))))+.05*eo(p(t,T[8]-.1,.6))*(1-eo(p(t,T[9]-.2,.3))),hit=t>T[4]+D[4]*.60+.17&&t<T[4]+D[4]*.60+.42?Math.sin((t)*90)*7*(1-(t-T[4]-D[4]*.60-.17)/.25):0;
 $('cam').style.transform='translate('+hit+'px,'+hit*.6+'px) scale('+z+')';
 var c=bk(p(t,T[9]-.05,.45)); sh($('cta'),cl(c*2),'translateY('+mix(70,0,c)+'px)'); $('ai').style.opacity=.9;
}
seek(0);</script>'''
html=html.replace('F1B',f1b).replace('F1)',f1+')').replace('F2)',f2+')').replace('TT,D=DD,END=EE',json.dumps(T)+',D='+json.dumps([l['d'] for l in L])+',END='+str(END))
open('scene.html','w').write(html)
