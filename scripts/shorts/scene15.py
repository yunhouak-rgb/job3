import sys,json; sys.path.insert(0,'.')
from common import *
T,D,E=times('e15',[.35,.25,.5,.25,.6,.3,.4,.8,2.4])
IMGS=[0,1,1,2,2,3,3,3,3]
BUB=[('l','1분 동안<br>자기소개 해 보세요.'),('r','저는 서울에서 태어나<br>화목한 가정에서…'),None,('r','토익 900점, 컴활 1급,<br>한국사 1급, 공모전 수상!'),None,None,('r','저는 숫자로 문제를 푸는 사람입니다.<br>알바 때 재고표를 바꿔 버리는 재료를 줄였고,<br>그 경험을 영업관리에서 쓰고 싶습니다.'),None,None]
CAP=['','','성장 과정부터 시작하면<br><b>듣기도 전에 지칩니다</b>','','스펙 나열은<br><b>이력서에 이미 있음</b>','기억에 남는<br><b>1분 자기소개는?</b>','','<b>한 줄</b>로 정의 → <b>경험 하나</b>로 증명<br>→ <b>지원 직무</b>로 연결','']
STAMP={1:('감점','#e2471f'),3:('감점','#e2471f'),6:('기억에 남음','#1f9d55')}
css='''.ph{left:-40px;top:-40px;width:1160px;height:2000px;object-fit:cover;visibility:hidden}
#hook{left:60px;top:170px;width:960px;font-weight:900;font-size:118px;line-height:1.14;letter-spacing:-.05em;color:#1d1d22;visibility:hidden}
#hook b{background:#1d1d22;color:#ffe14d;padding:0 20px;border-radius:18px}
.bub{position:absolute;width:fit-content;max-width:940px;background:#fff;border:7px solid #1d1d22;border-radius:44px;padding:26px 38px;font-weight:800;font-size:48px;line-height:1.3;letter-spacing:-.04em;visibility:hidden;box-shadow:8px 10px 0 #1d1d22}
.bub:after{content:'';position:absolute;bottom:-34px;width:40px;height:40px;background:#fff;border-right:7px solid #1d1d22;border-bottom:7px solid #1d1d22}
.bl{left:50px;top:600px;transform-origin:20% 100%}.bl:after{left:110px;transform:rotate(45deg)}
.br{right:50px;top:560px;text-align:right;transform-origin:80% 100%}.br:after{right:110px;transform:rotate(45deg)}
#cap{left:60px;top:190px;width:960px;background:#1d1d22;color:#fff;border-radius:40px;padding:34px 44px;font-weight:800;font-size:66px;line-height:1.3;letter-spacing:-.04em;text-align:center;visibility:hidden}
#cap b{color:#ffe14d}
#st{position:absolute;right:60px;top:1480px;border:12px solid;border-radius:26px;padding:10px 36px;font-weight:900;font-size:96px;letter-spacing:-.03em;background:#ffffffd9;visibility:hidden}
#end{left:0;top:0;width:1080px;height:1920px;background:#1d1d22d9;visibility:hidden}
#endt{left:60px;top:560px;width:960px;text-align:center;font-weight:900;font-size:104px;line-height:1.2;letter-spacing:-.05em;color:#fff;visibility:hidden}
#endt b{color:#ffe14d}#endq{left:60px;top:1000px;width:960px;text-align:center;font-weight:800;font-size:54px;color:#fff;opacity:.85;visibility:hidden}'''
body='<style>'+css+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="img/s{i+1}.jpg">' for i in range(4))
body+='<div class=abs id=hook>1분 자기소개,<br><b>첫 문장</b>에서 갈립니다</div>'
body+=''.join(f'<div class="bub {"bl" if b[0]=="l" else "br"}" id=b{i}>{b[1]}</div>' for i,b in enumerate(BUB) if b)
body+='<div class=abs id=cap></div><div id=st></div><div class=abs id=end></div><div class=abs id=endt>여러분의 자기소개<br><b>첫 문장은?</b></div><div class=abs id=endq>댓글로 남겨 주세요</div>'
js='var IMGS='+json.dumps(IMGS)+',CAP='+json.dumps(CAP,ensure_ascii=False)+',BI='+json.dumps([i for i,b in enumerate(BUB) if b])+',ST='+json.dumps(STAMP,ensure_ascii=False)+''';
var lastCap=-1,lastSt=-1;
function seg(t){var s=0;for(var i=0;i<T.length;i++)if(t>=T[i]-.15)s=i;return s;}
function seek(t){
 var s=seg(t),k=IMGS[s],ks=T[IMGS.indexOf(k)]-.15,u=t-ks;
 for(var i=0;i<4;i++){var e=$('p'+i);
  if(i==k){var sl=k?eo(p(u,0,.3)):1,x=(1-sl)*700,y=0,sc=1+.03*cl(u/7),r=(1-sl)*4;
   if(k==1){x+=Math.sin(t*55)*7*(1-p(u,.3,.8));}
   e.style.zIndex=2;sh(e,1,'translate('+x+'px,'+y+'px) rotate('+r+'deg) scale('+sc+')');}
  else if(i==k-1&&u<.35){e.style.zIndex=1;sh(e,1,'translateX('+(-eo(p(u,0,.3))*300)+'px)');}
  else sh(e,0);}
 $('hook').style.zIndex=5; sh($('hook'),1-p(t,T[0]+D[0]-.1,.25));
 for(var j=0;j<BI.length;j++){var i=BI[j],e=$('b'+i);e.style.zIndex=6;var a=T[i]-.05,b=T[i]+D[i]+(i==6?.9:.35),v=bk(p(t,a,.3));
  var base=e.classList.contains('bl')?'':'';sh(e,Math.min(cl(v*2),1-p(t,b,.15)),'scale('+mix(.4,1,v)+')');}
 var c=-1;for(var i=0;i<T.length;i++)if(CAP[i]&&t>=T[i]-.05&&t<T[i]+D[i]+(i==7?2.0:.4))c=i;
 var cp=$('cap');cp.style.zIndex=7;
 if(c>=0){if(c!=lastCap){cp.innerHTML=CAP[c];lastCap=c;}var v=bk(p(t,T[c]-.05,.25));sh(cp,Math.min(cl(v*2),1-p(t,T[c]+D[c]+(c==7?1.85:.25),.15)),'scale('+mix(.85,1,v)+')');}else sh(cp,0);
 var sti=-1;for(var key in ST){var i=+key,a=(i==6?T[i]+D[i]-.4:T[i]+D[i]-.1),b=(i==6?T[7]+D[7]+.4:T[i+1]+D[i+1]+.2);if(t>=a&&t<b)sti=i;}
 var se=$('st');se.style.zIndex=8;
 if(sti>=0){var q=ST[sti];if(sti!=lastSt){se.textContent=q[0];se.style.color=q[1];se.style.borderColor=q[1];lastSt=sti;}var a=(sti==6?T[6]+D[6]-.4:T[sti]+D[sti]-.1),v=eo(p(t,a,.18));sh(se,cl(v*3),'rotate(-12deg) scale('+mix(2.2,1,v)+')');}else sh(se,0);
 var ev=eo(p(t,T[8]-.2,.4));$('end').style.zIndex=9;sh($('end'),ev);
 var e2=bk(p(t,T[8]-.1,.4));$('endt').style.zIndex=10;sh($('endt'),cl(e2*2),'scale('+mix(.8,1,e2)+')');
 $('endq').style.zIndex=10;sh($('endq'),eo(p(t,T[8]+D[8]+.2,.4)));$('ai').style.zIndex=11;
}'''
out('e15','#fdf6ec',body,js,T,D,E)
json.dump({'STAMPT':[T[1]+D[1]-.1,T[3]+D[3]-.1,T[6]+D[6]-.4]},open('e15/ev.json','w'))
