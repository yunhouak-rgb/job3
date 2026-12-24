import sys,json; sys.path.insert(0,'.')
from common import *
T,D,E=times('e11',[.5,.8,.8,.8,.8,1.0,3.0])
IT=['열심히 일한 사람보다<br><b>정치 잘하는 사람</b>이 승진할 때','성과는 <b>상사의 몫</b><br>실수는 <b>부하의 몫</b>일 때','능력 있는 동료가 떠나는데<br><b>아무도 붙잡지 않을 때</b>','불합리한 일을 말했는데<br><b>예민한 사람</b>이 될 때','어려움은 함께 나누고<br><b>성과는 나누지 않을 때</b>']
css='''.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;visibility:hidden;transform-origin:50% 35%}
#shade{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#0009 0%,#0000 30%,#0000 52%,#000c 75%,#000e 100%)}
#hook{left:64px;top:1080px;width:960px;font-weight:900;font-size:118px;line-height:1.1;letter-spacing:-.05em;color:#fff;visibility:hidden}
#hook b{color:#ffd21f}
#tag{left:64px;top:150px;padding:10px 26px;background:#ffd21f;color:#14161d;font-weight:900;font-size:46px;border-radius:12px;visibility:hidden}
.num{left:64px;top:1050px;font-weight:900;font-size:150px;line-height:1;color:#ffd21f;letter-spacing:-.04em;visibility:hidden}
.num small{font-size:56px;color:#fff;opacity:.7;margin-left:8px}
.it{left:64px;top:1230px;width:960px;font-weight:800;font-size:78px;line-height:1.28;letter-spacing:-.045em;color:#fff;visibility:hidden}
.it b{color:#ffd21f;font-weight:900}
#end{left:0;top:0;width:1080px;height:1920px;background:#0b0c10e6;visibility:hidden}
#endt{left:64px;top:640px;width:960px;font-weight:900;font-size:104px;line-height:1.2;letter-spacing:-.05em;color:#fff;visibility:hidden}
#endt b{color:#ffd21f}
#endq{left:64px;top:1120px;width:960px;font-weight:800;font-size:58px;color:#fff;opacity:.85;visibility:hidden}
#ai{color:#fff;opacity:.6}'''
body='<style>'+css+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="img/s{i+1}.jpg">' for i in range(6))+'<div id=shade class=abs></div><div id=tag class=abs>퇴사 신호</div>'
body+='<div class=abs id=hook>직원이 회사에<br><b>정이 떨어지는</b><br>순간</div>'
body+=''.join(f'<div class="abs num" id=n{i}>{i+1}<small>/ 5</small></div><div class="abs it" id=t{i}>{IT[i]}</div>' for i in range(5))
body+='<div class=abs id=end></div><div class=abs id=endt>직원은<br>하루아침에<br><b>떠나지 않습니다</b></div><div class=abs id=endq>몇 번까지 겪어 봤나요?</div>'
js='''
function seek(t){
 var seg=0;for(var i=0;i<T.length;i++)if(t>=T[i]-.25)seg=i;
 var img=seg<=5?seg:0; if(seg==0)img=0;
 for(var i=0;i<6;i++){var e=$('p'+i);var on=i==img;var a=(i==0?0:T[i]-.25);var k=cl((t-a)/5);
  e.style.visibility=on?'visible':'hidden';e.style.transform='scale('+(1.03+.07*k)+') translateY('+(-20*k)+'px)';}
 sh($('hook'),seg==0?1:0,'scale(1)'); sh($('tag'),seg<6?1:0);
 for(var i=0;i<5;i++){var s=T[i+1]-.25,on=seg==i+1;var kn=p(t,s,.2),kt=p(t,s+.08,.3);
  sh($('n'+i),on?1:0,'scale('+mix(1.4,1,bk(kn))+')');
  sh($('t'+i),on?1:0,'translateY('+mix(40,0,eo(kt))+'px)');}
 var ke=p(t,T[6]-.3,.5);sh($('end'),seg==6?ke:0);sh($('endt'),seg==6?1:0,'translateY('+mix(30,0,eo(ke))+'px)');
 sh($('endq'),t>=T[6]+D[6]+.2?1:0,'scale('+mix(1.2,1,bk(p(t,T[6]+D[6]+.2,.3)))+')');
}'''
out('e11','#000',body.replace('',''),js,T,D,E)
