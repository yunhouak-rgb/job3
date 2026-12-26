import sys,json; sys.path.insert(0,'.')
from common import *
T,D,E=times('e14',[.3,.5,.6,.6,.6,2.4])
IMGS=[0,0,1,2,3,3]
# 카드: (줄, 제목, [(상대시각, 본문)])
CARD={1:('', '흔히 말하는 <b>탈락 시그널</b>',[]),
2:('탈락 시그널 #1','면접관이 <b>무표정</b>했다',[(2.3,'표정을 안 드러내는 게 <b>원칙</b>인 면접관이 많습니다'),(5.4,'모든 지원자에게 <b>똑같이</b>')]),
3:('탈락 시그널 #2','면접이 <b>빨리</b> 끝났다',[(2.0,'면접 시간은 보통 <b>미리 정해져</b> 있습니다'),(4.3,'짧다고 떨어진 게 <b>아닙니다</b>')]),
4:('그럼 뭘 해야 할까','결과는 이미 정해져 있습니다',[(3.6,'시그널 찾기 말고 <b>받은 질문을 적어 두기</b>'),(7.0,'다음 면접에서 쓸 수 있는 건 <b>그것뿐</b>')])}
STAMP={2:(2.0,'근거 없음','#e2471f'),3:(1.8,'근거 없음','#e2471f'),4:(3.5,'이게 진짜','#1f9d55')}
css='''.ph{left:-40px;top:-40px;width:1160px;height:2000px;object-fit:cover;visibility:hidden}
#hook{left:60px;top:170px;width:960px;font-weight:900;font-size:122px;line-height:1.14;letter-spacing:-.05em;color:#1d1d22;visibility:hidden}
#hook b{background:#1d1d22;color:#ffe14d;padding:0 20px;border-radius:18px}
#th{position:absolute;right:60px;top:560px;width:fit-content;max-width:900px;background:#fff;border:7px solid #1d1d22;border-radius:60px;padding:28px 42px;font-weight:800;font-size:56px;line-height:1.3;letter-spacing:-.04em;visibility:hidden;box-shadow:8px 10px 0 #1d1d22;text-align:right}
#th i,#th u{position:absolute;background:#fff;border:6px solid #1d1d22;border-radius:50%}
#card{left:60px;top:150px;width:960px;background:#fff;border:7px solid #1d1d22;border-radius:44px;padding:30px 40px 34px;visibility:hidden;box-shadow:10px 12px 0 #1d1d22}
#ck{font-weight:800;font-size:40px;color:#e2471f;letter-spacing:-.02em;margin-bottom:6px}
#ct{font-weight:900;font-size:76px;line-height:1.2;letter-spacing:-.05em;color:#1d1d22}
#ct b{background:linear-gradient(transparent 58%,#ffe14d 58%)}
.cl{font-weight:700;font-size:48px;line-height:1.35;letter-spacing:-.04em;color:#33333a;margin-top:18px;padding-left:44px;position:relative;visibility:hidden}
.cl:before{content:'→';position:absolute;left:0;color:#e2471f;font-weight:900}
.cl b{color:#1d1d22;font-weight:900}
#st{position:absolute;right:60px;top:1620px;border:12px solid;border-radius:26px;padding:10px 36px;font-weight:900;font-size:96px;letter-spacing:-.03em;background:#ffffffd9;visibility:hidden}
#end{left:0;top:0;width:1080px;height:1920px;background:#1d1d22d9;visibility:hidden}
#endt{left:60px;top:560px;width:960px;text-align:center;font-weight:900;font-size:100px;line-height:1.2;letter-spacing:-.05em;color:#fff;visibility:hidden}
#endt b{color:#ffe14d}#endq{left:60px;top:1000px;width:960px;text-align:center;font-weight:800;font-size:54px;color:#fff;opacity:.85;visibility:hidden}'''
body='<style>'+css+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="img/s{i+1}.jpg">' for i in range(4))
body+='<div class=abs id=hook>면접 탈락 시그널,<br><b>믿지 마세요</b></div>'
body+='<div id=th>면접관 표정이 안 좋았는데…<br><b style="color:#e2471f">나 떨어진 건가?</b><i style="width:44px;height:44px;right:120px;bottom:-58px"></i><u style="width:26px;height:26px;right:96px;bottom:-96px"></u></div>'
body+='<div class=abs id=card><div id=ck></div><div id=ct></div><div class=cl id=l0></div><div class=cl id=l1></div></div><div id=st></div>'
body+='<div class=abs id=end></div><div class=abs id=endt>여러분이 들어 본<br><b>탈락 시그널은?</b></div><div class=abs id=endq>댓글로 남겨 주세요</div>'
js='var IMGS='+json.dumps(IMGS)+',CARD='+json.dumps(CARD,ensure_ascii=False)+',ST='+json.dumps(STAMP,ensure_ascii=False)+''';
var lastC=-1,lastS=-1;
function seg(t){var s=0;for(var i=0;i<T.length;i++)if(t>=T[i]-.15)s=i;return s;}
function seek(t){
 var s=seg(t),k=IMGS[s],ks=T[IMGS.indexOf(k)]-.15,u=t-ks;
 for(var i=0;i<4;i++){var e=$('p'+i);
  if(i==k){var sl=k?eo(p(u,0,.3)):1,x=(1-sl)*700,sc=1+.03*cl(u/8),r=(1-sl)*4;e.style.zIndex=2;sh(e,1,'translate('+x+'px,0) rotate('+r+'deg) scale('+sc+')');}
  else if(i==k-1&&u<.35){e.style.zIndex=1;sh(e,1,'translateX('+(-eo(p(u,0,.3))*300)+'px)');}
  else sh(e,0);}
 $('hook').style.zIndex=5; sh($('hook'),1-p(t,T[1]-.3,.25));
 var th=$('th');th.style.zIndex=6;var v=bk(p(t,T[0]-.05,.3));sh(th,Math.min(cl(v*2),1-p(t,T[0]+D[0]+.3,.15)),'scale('+mix(.4,1,v)+')');th.style.transformOrigin='85% 100%';
 var c=-1;for(var key in CARD){var i=+key;if(t>=T[i]-.05&&t<T[i]+D[i]+.45)c=i;}
 var cd=$('card');cd.style.zIndex=7;
 if(c>=0){var q=CARD[c];if(c!=lastC){$('ck').innerHTML=q[0];$('ck').style.display=q[0]?'block':'none';$('ct').innerHTML=q[1];for(var j=0;j<2;j++)$('l'+j).innerHTML=q[2][j]?q[2][j][1]:'';lastC=c;}
  var v=bk(p(t,T[c]-.05,.28));sh(cd,Math.min(cl(v*2),1-p(t,T[c]+D[c]+.3,.15)),'scale('+mix(.85,1,v)+')');
  for(var j=0;j<2;j++){var e=$('l'+j);if(q[2][j]){e.style.display='block';var w=eo(p(t,T[c]+q[2][j][0],.3));sh(e,w,'translateX('+(1-w)*40+'px)');}else e.style.display='none';}}
 else sh(cd,0);
 var sti=-1;for(var key in ST){var i=+key;if(t>=T[i]+ST[key][0]&&t<T[i]+D[i]+.45)sti=i;}
 var se=$('st');se.style.zIndex=8;
 if(sti>=0){var q=ST[sti];if(sti!=lastS){se.textContent=q[1];se.style.color=q[2];se.style.borderColor=q[2];lastS=sti;}var v=eo(p(t,T[sti]+q[0],.18));sh(se,cl(v*3),'rotate(-12deg) scale('+mix(2.2,1,v)+')');}else sh(se,0);
 var ev=eo(p(t,T[5]-.2,.4));$('end').style.zIndex=9;sh($('end'),ev);
 var e2=bk(p(t,T[5]-.1,.4));$('endt').style.zIndex=10;sh($('endt'),cl(e2*2),'scale('+mix(.8,1,e2)+')');
 $('endq').style.zIndex=10;sh($('endq'),eo(p(t,T[5]+D[5]+.2,.4)));$('ai').style.zIndex=11;
}'''
out('e14','#fdf6ec',body,js,T,D,E)
json.dump({'STAMPT':[T[i]+STAMP[i][0] for i in STAMP],'CL':[T[i]+x[0] for i in CARD for x in CARD[i][2]]},open('e14/ev.json','w'))
