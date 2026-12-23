import sys,json; sys.path.insert(0,'.')
from common import *
T,D,E=times('e8',[.35,.3,.3,.35,.3,.3,.35,1.6])
info=json.load(open('e8/shots/info.json'))
K=876/360
H=['내 취업 준비<br><b>지금 몇 점?</b>','가입 없이<br><b>40문항</b>','고르기만<br><b>하면 끝</b>','<b>5~10분</b><br>결과 바로','<b>점수 · 등급</b><br>바로 확인','어디부터<br><b>채울지</b>','할 일까지<br><b>무료</b>','프로필<br><b>링크 ↗</b>']
imgs=['s0','s1_1','s1_2','s1_3','s1_4','s2_8','s2_16','s2_24','s2_32','s2_39','s3_submit','res_tall']
css='''#band{left:0;top:0;width:1080px;height:560px;background:#14161d}
.hd{position:absolute;left:80px;top:150px;font-weight:900;font-size:150px;line-height:1.08;letter-spacing:-.055em;color:#fff;white-space:nowrap;visibility:hidden;transform-origin:0 50%}
.hd b{color:#ffd21f;font-weight:900}
#ph{left:90px;top:620px;width:900px;height:1250px;border:12px solid #14161d;border-radius:52px;overflow:hidden;background:#fff;box-shadow:0 30px 70px rgba(20,22,29,.28)}
#ph img{position:absolute;left:0;top:0;width:876px;visibility:hidden}
#tap{width:110px;height:110px;border-radius:50%;border:10px solid #ff4d2e;background:rgba(255,77,46,.18);visibility:hidden}
#ai{color:rgba(255,255,255,.7)}'''
body='<style>'+css+'</style><div id=band class=abs></div>'+''.join(f'<div class=hd id=h{i}>{h}</div>' for i,h in enumerate(H))+'<div id=ph class=abs>'+''.join(f'<img id=i_{n} src="shots/{n}.jpg">' for n in imgs)+'</div><div id=tap class=abs></div>'
op={i:info[f'opt{i}'][1] for i in range(1,5)}; op[5]=info['submit'][1]-info['scrollY']
js=f'''var K={K},OP={json.dumps(op)};var IM={json.dumps(imgs)};
function state(t){{
 var a=T[1],b=T[2],c=T[3],d=T[4],e=T[5],f=T[6];
 var taps=[[a+1.1,1,540],[b+.7,2,950],[b+1.7,3,1420],[b+2.7,4,1770],[c+1.95,5,50]];
 var img='s0',off=0,tp=null;
 if(t<a) {{img='s0';off=0;}}
 else if(t<b){{off=mix(0,540,eo(p(t,a+.1,.7)));img=t>=a+1.1?'s1_1':'s0';}}
 else if(t<c){{off=540;img='s1_1';
   if(t>=b)off=mix(540,950,eo(p(t,b,.5)));
   if(t>=b+.7)img='s1_2';
   if(t>=b+1.0)off=mix(950,1420,eo(p(t,b+1.0,.5)));
   if(t>=b+1.7)img='s1_3';
   if(t>=b+2.0)off=mix(1420,1770,eo(p(t,b+2.0,.5)));
   if(t>=b+2.7)img='s1_4';}}
 else if(t<d){{var k=Math.floor((t-c)/.32),L=['s2_8','s2_16','s2_24','s2_32','s2_39','s3_submit'];img=L[Math.min(k,5)];off=img=='s3_submit'?50:70;}}
 else {{img='res_tall';off=0;
   if(t>=e)off=mix(0,440,eo(p(t,e,.7)));
   if(t>=f)off=mix(440,1190,eo(p(t,f,.8)));
   if(t>=f+2.4)off=mix(1190,1690,eo(p(t,f+2.4,.9)));}}
 taps.forEach(x=>{{var dt=t-x[0];if(dt>=-.12&&dt<.45)tp=[x[1],dt];}});
 return [img,off,tp];
}}
function seek(t){{var cur=0;for(var i=0;i<T.length;i++)if(t>=T[i]-.06)cur=i;
 for(var i=0;i<T.length;i++){{var e=$('h'+i),on=i==cur;var k=i==0?1:p(t,T[i]-.06,.16);sh(e,on?1:0,'scale('+mix(1.15,1,eo(k))+')');}}
 var s=state(t);IM.forEach(n=>{{var e=$('i_'+n);if(n==s[0]){{e.style.visibility='visible';e.style.transform='translateY('+(-s[1]*K)+'px)';}}else e.style.visibility='hidden';}});
 var tp=$('tap');if(s[2]){{var q=s[2][0],dt=s[2][1],y=620+12+(OP[q]+26-s[1])*K,x=90+12+(q==5?180:130)*K;var k2=cl((dt+.12)/.5);tp.style.left=(x-55)+'px';tp.style.top=(y-55)+'px';sh(tp,1-k2*k2,'scale('+mix(.6,1.5,eo(k2))+')');}}else sh(tp,0);
}}'''
out('e8','#faf8f2',body,js,T,D,E)
