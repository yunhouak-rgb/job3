import sys,json; sys.path.insert(0,'.')
from common import *
L=json.load(open('e10/lines.json'))
S=4.3; T=[0.45+i*S for i in range(5)]; END=T[-1]+S+2.6
json.dump({'T':T,'D':[l['d'] for l in L],'END':END},open('e10/time.json','w'))
SAY=['편하게 얘기해 봐요','급한 거 아니에요~','한번 고민해 볼게요','그건 다음 주에 얘기합시다','넵! 알겠습니다!']
TR=['답은 이미<br>정해져 있음','오늘<br>퇴근 전까지','안 함','주말에<br>갑자기 연락 옴','하나도<br>모르겠음']
WHO=['팀장님','팀장님','팀장님','팀장님','신입']
css='''.ph{left:0;top:0;width:1080px;height:1920px;object-fit:cover;visibility:hidden;transform-origin:50% 40%}
#shade{left:0;top:0;width:1080px;height:760px;background:linear-gradient(#000a,#0000)}
#hook{left:60px;top:150px;width:960px;font-weight:900;font-size:128px;line-height:1.08;letter-spacing:-.05em;color:#fff;text-shadow:0 6px 24px #0008;visibility:hidden}
#hook b{color:#ffd21f}
.say{left:60px;top:250px;max-width:960px;background:#fff;color:#14161d;border-radius:44px;padding:26px 44px;font-weight:800;font-size:74px;letter-spacing:-.04em;box-shadow:0 14px 40px #0006;visibility:hidden;transform-origin:10% 100%}
.say small{display:block;font-size:34px;color:#7c8791;font-weight:700;margin-bottom:6px}
.tr{left:60px;top:1180px;background:#14161d;color:#ffd21f;border-radius:30px;padding:28px 46px;font-weight:900;font-size:120px;line-height:1.1;letter-spacing:-.05em;box-shadow:0 18px 50px #0008;visibility:hidden;transform-origin:0 50%}
.tr i{display:block;font-style:normal;font-size:40px;color:#fff;font-weight:800;letter-spacing:0;margin-bottom:10px}
.num{left:60px;top:90px;width:110px;height:110px;border-radius:50%;background:#ffd21f;color:#14161d;font-weight:900;font-size:64px;display:flex;align-items:center;justify-content:center;visibility:hidden}
#end{left:0;top:0;width:1080px;height:1920px;background:#14161ddd;visibility:hidden}
#endt{left:70px;top:600px;width:940px;font-weight:900;font-size:130px;line-height:1.15;letter-spacing:-.05em;color:#fff;visibility:hidden}
#endt b{color:#ffd21f}#endt p{font-size:56px;font-weight:700;color:#fff;margin-top:40px;letter-spacing:-.02em;opacity:.85}
#ai{color:#fff;opacity:.6;top:40px}'''
body='<style>'+css+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="img/tl_s{i+1}.jpg">' for i in range(5))+'<div id=shade class=abs></div>'
body+=''.join(f'<div class="abs num" id=n{i}>{i+1}</div><div class="abs say" id=s{i}><small>{WHO[i]}</small>“{SAY[i]}”</div><div class="abs tr" id=t{i}><i>번역</i>{TR[i]}</div>' for i in range(5))
body+='<div class=abs id=hook>팀장님 말<br><b>번역해 드림</b></div><div class=abs id=end></div><div class=abs id=endt>우리 팀장님은<br><b>몇 번?</b><p>댓글로 알려 주세요</p></div>'
js='''var S=%s;
function seek(t){
 for(var i=0;i<5;i++){var a=T[i]-0.45,b=a+S,on=t>=a-(i==0?1:0)&&(i==4?t<END:t<b);
  var e=$('p'+i);var k=cl((t-a)/S);var z=1.04+0.06*k, sx=0, sy=0;
  var tp=T[i]+1.75; if(t>tp&&t<tp+.25){var q=(1-(t-tp)/.25);sx=Math.sin(t*90)*14*q;sy=Math.cos(t*70)*10*q;z+=.04*q;}
  e.style.visibility=on?'visible':'hidden';e.style.transform='translate('+sx+'px,'+sy+'px) scale('+z+')';
  var showUI=on&&(i>0||t>=T[0]+0.0)&&t<END-2.6;
  var ks=p(t,T[i]-.05,.22);sh($('s'+i),showUI&&t>=T[i]-.05?1:0,'scale('+mix(.6,1,bk(ks))+')');
  var kt=p(t,tp,.2);sh($('t'+i),showUI&&t>=tp?1:0,'scale('+mix(1.6,1,eo(kt))+') rotate('+mix(-6,-2,eo(kt))+'deg)');
  sh($('n'+i),showUI?1:0);
 }
 var hk=t<T[0]-0.05;sh($('hook'),hk?1:0);
 var ke=p(t,END-2.6,.3);sh($('end'),t>=END-2.6?ke:0);sh($('endt'),t>=END-2.6?1:0,'scale('+mix(1.2,1,bk(ke))+')');
}'''%S
out('e10','#000',body,js,T,[l['d'] for l in L],END)
