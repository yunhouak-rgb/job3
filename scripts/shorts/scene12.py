import sys,json; sys.path.insert(0,'.')
from common import *
T,D,E=times('e12',[.4,.3,.7,2.4,1.5,2.1,.9,2.6])
# 이벤트 시각(오디오와 공유)
ty=[(T[1]+.2,T[1]+3.0,'혹시 괜찮으시면…','t'),(T[1]+3.9,T[1]+4.35,'혹시 괜찮으시면…','d'),(T[1]+4.6,T[1]+5.6,'연차 쓰겠습니다','t'),(T[1]+6.3,T[1]+6.8,'연차 쓰겠습니다','d'),(T[1]+7.0,T[2]+1.1,'팀장님! 다음 주 금요일 연차 써도 될까요?','t')]
SEND=T[2]+1.6; READ=T[3]+.1; CL=[T[3]+D[3]+.15,T[3]+D[3]+.95,T[3]+D[3]+1.75]
DING1=T[5]-1.2; DING2=T[6]-1.9; STING=T[6]-.05
json.dump({'ty':ty,'SEND':SEND,'READ':READ,'CL':CL,'DING1':DING1,'DING2':DING2,'STING':STING},open('e12/ev.json','w'),ensure_ascii=False)
CAP=['오늘은 진짜 말한다.<br><b>연차 쓴다고.</b>','혹시 괜찮으시면… <b>아니야.</b><br>쓰겠습니다… 하, <b>이건 너무 세.</b>','에라 모르겠다.<br><b>전송!</b>','어, 읽었다.<br>근데… <b>답이 없어.</b>','','하… <b>살았다.</b>','<b>네…? 네??</b>','']
css='''.ph{left:-40px;top:-40px;width:1160px;height:2000px;object-fit:cover;visibility:hidden}
#chat{left:60px;top:150px;width:960px;background:#fff;border:7px solid #1d1d22;border-radius:46px;padding:26px 34px 30px;visibility:hidden;box-shadow:10px 12px 0 #1d1d22}
#hd{display:flex;align-items:center;gap:20px;font-weight:900;font-size:44px;padding-bottom:18px;border-bottom:4px solid #eee;margin-bottom:22px}
#hd i{width:70px;height:70px;border-radius:50%;background:#2f4a8a;border:5px solid #1d1d22;flex:none}
.row{display:flex;margin-top:16px;align-items:flex-end;gap:12px;visibility:hidden}
.me{justify-content:flex-end}.bb{max-width:720px;padding:20px 30px;border-radius:32px;font-weight:800;font-size:46px;line-height:1.3;letter-spacing:-.03em;border:5px solid #1d1d22}
.me .bb{background:#ffe14d}.you .bb{background:#f1f2f5}
.rd{font-size:30px;font-weight:800;color:#e8a300;white-space:nowrap}
#inp{margin-top:22px;border:5px solid #1d1d22;border-radius:30px;padding:16px 26px;font-size:42px;font-weight:700;min-height:90px;background:#fafafa;color:#1d1d22;letter-spacing:-.02em}
#inp.em{color:#aab}
#cur{display:inline-block;width:5px;height:44px;background:#1d1d22;vertical-align:-6px;margin-left:3px}
#hook{left:60px;top:200px;width:960px;font-weight:900;font-size:124px;line-height:1.12;letter-spacing:-.05em;color:#1d1d22;visibility:hidden}
#hook b{background:#1d1d22;color:#ffe14d;padding:0 20px;border-radius:18px}
#cap{left:60px;top:1590px;width:960px;background:#fff;border:7px solid #1d1d22;border-radius:40px;padding:30px 40px;font-weight:800;font-size:62px;line-height:1.3;letter-spacing:-.04em;text-align:center;visibility:hidden;box-shadow:10px 12px 0 #1d1d22}
#cap b{color:#e2471f}
#clk{left:0;width:1080px;top:650px;text-align:center;visibility:hidden}
#clk span{display:inline-block;background:#1d1d22;color:#fff;font-weight:900;font-size:96px;padding:16px 50px;border-radius:70px;letter-spacing:-.03em}
.th{position:absolute;background:#fff;border:7px solid #1d1d22;border-radius:60px;padding:24px 40px;font-family:P;font-weight:800;font-size:60px;letter-spacing:-.04em;visibility:hidden;box-shadow:8px 10px 0 #1d1d22;white-space:nowrap}
#end{left:0;top:0;width:1080px;height:1920px;background:#1d1d22d9;visibility:hidden}
#endt{left:60px;top:620px;width:960px;text-align:center;font-weight:900;font-size:120px;line-height:1.18;letter-spacing:-.05em;color:#fff;visibility:hidden}
#endt b{color:#ffe14d}#endq{left:60px;top:1080px;width:960px;text-align:center;font-weight:800;font-size:56px;color:#fff;opacity:.85;visibility:hidden}
#fl{left:0;top:0;width:1080px;height:1920px;background:#fff;opacity:0}'''
body='<style>'+css+'</style>'+''.join(f'<img class="abs ph" id=p{i} src="img/s{i+1}.jpg">' for i in range(6))
body+='<div class=abs id=hook>연차 쓴다고<br><b>말하기까지</b></div>'
body+='<div class=abs id=chat><div id=hd><i></i>팀장님</div><div class="row me" id=m0><span class=rd id=rd>1</span><div class=bb>팀장님! 다음 주 금요일<br>연차 써도 될까요?</div></div><div class="row you" id=m1><div class=bb>ㅇㅋ</div></div><div class="row you" id=m2><div class=bb>근데 그날 팀 워크숍인 거<br>알죠?</div></div><div id=inp></div></div>'
body+='<div class=abs id=clk><span id=clkt>1분</span></div>'
body+='<div class=th id=h0 style="left:90px;top:230px">내가 뭘 잘못했나?</div><div class=th id=h1 style="left:300px;top:430px">바쁜 시기였나?</div><div class=th id=h2 style="left:150px;top:630px">설마… <span style="color:#e2471f">나 찍힌 건가?</span></div>'
body+='<div class=abs id=cap></div><div class=abs id=end></div><div class=abs id=endt>여러분 회사도<br><b>이래요?</b></div><div class=abs id=endq>연차 말할 때 제일 떨렸던 순간, 댓글로</div><div class=abs id=fl></div>'
js='var EV='+json.dumps(json.load(open('e12/ev.json')),ensure_ascii=False)+',CAP='+json.dumps(CAP,ensure_ascii=False)+';'+'''
var IMG=[[0,0],[1,0],[2,1],[3,2],[4,3],[5,4],[6,5],[7,5]];
function imgAt(t){ // 장면 번호
 if(t>=EV.STING) return 5; if(t>=T[5]-.15) return 4; if(t>=EV.CL[1]) return 3; if(t>=EV.READ-.3) return 2; if(t>=T[2]-.1) return 1; return 0;}
function start(k){return [0,T[2]-.1,EV.READ-.3,EV.CL[1],T[5]-.15,EV.STING][k];}
var lastCap=-1;
function seek(t){
 var k=imgAt(t),s0=start(k),u=t-s0;
 for(var i=0;i<6;i++){var e=$('p'+i);
  if(i==k){var x=0,y=0,sc=1+.035*cl(u/6),r=0,sl=k?eo(p(u,0,.32)):1;
   x=(1-sl)*700; r=(1-sl)*4;
   if(k==1){x+=Math.sin(t*70)*6*(1-p(u,.3,.6));}
   if(k==3){x+=Math.sin(t*41)*4;y+=Math.cos(t*37)*3;}
   if(k==4){r+=Math.sin(u*2.2)*1.2;}
   if(k==5){var a=1-p(u,0,.7);x+=Math.sin(t*60)*22*a;y+=Math.cos(t*53)*16*a;sc+=.06*(1-eo(p(u,0,.4)));}
   sh(e,1,'translate('+x+'px,'+y+'px) rotate('+r+'deg) scale('+sc+')');e.style.zIndex=2;}
  else if(i==k-1&&t-s0<.35){sh(e,1,'translateX('+(-eo(p(u,0,.32))*300)+'px)');e.style.zIndex=1;}
  else sh(e,0);}
 // 훅
 sh($('hook'),1-p(t,T[1]-.3,.25));
 $('hook').style.zIndex=5;
 // 채팅
 var ch=$('chat'),ci=bk(p(t,T[1]-.25,.35)),co=p(t,T[4]-.25,.2),cb=bk(p(t,EV.DING1-.15,.3));
 var cv=t<T[4]-.05?ci:(t>=EV.DING1-.15&&t<T[7]-.2?cb:0); if(t>=T[4]-.25&&t<T[4]-.05)cv=1-co;
 sh(ch,cl(cv*2),'scale('+mix(.8,1,cv)+')');ch.style.transformOrigin='50% 0';ch.style.zIndex=5;
 // 입력창 타이핑
 var txt='',em=true;
 for(var j=0;j<EV.ty.length;j++){var q=EV.ty[j];if(t>=q[0]){var f=cl((t-q[0])/(q[1]-q[0])),n=q[2].length;txt=q[2].slice(0,Math.round(q[3]=='t'?f*n:(1-f)*n));em=false;}}
 if(t>=EV.SEND){txt='';}
 var blink=Math.floor(t*2.5)%2==0&&t<EV.SEND;
 $('inp').style.display=t>=EV.SEND+.2?'none':'block';
 $('inp').innerHTML=(txt||'<span style="color:#aab">메시지 입력</span>')+(blink?'<span id=cur></span>':'');
 var m0=bk(p(t,EV.SEND,.3));sh($('m0'),cl(m0*2),'translateY('+(1-m0)*60+'px) scale('+mix(.7,1,m0)+')');$('m0').style.transformOrigin='100% 100%';
 $('rd').textContent=t>=EV.READ?'읽음':'1';
 var m1=bk(p(t,EV.DING1,.3));sh($('m1'),cl(m1*2),'scale('+mix(.5,1,m1)+')');$('m1').style.transformOrigin='0 100%';
 var m2=bk(p(t,EV.DING2,.3));sh($('m2'),cl(m2*2),'scale('+mix(.5,1,m2)+')');$('m2').style.transformOrigin='0 100%';
 $('m1').style.display=t>=EV.DING1?'flex':'none';$('m2').style.display=t>=EV.DING2?'flex':'none';
 // 시계
 var cs=EV.CL,ci2=-1;for(var j=0;j<3;j++)if(t>=cs[j])ci2=j;
 var cv2=ci2<0?0:(t<cs[2]+.75?1:1-p(t,cs[2]+.75,.2));
 if(ci2>=0){$('clkt').textContent=['1분…','3분…','10분…'][ci2];var pop=bk(p(t,cs[ci2],.25));sh($('clk'),cv2,'scale('+mix(1.4,1,pop)+')');}else sh($('clk'),0);
 $('clk').style.zIndex=6;
 // 생각 풍선
 for(var j=0;j<3;j++){var a=[T[4],T[4]+2.1,T[4]+4.4][j],v=bk(p(t,a,.3)),o=1-p(t,T[4]+D[4]+.25,.2);var e=$('h'+j);sh(e,Math.min(cl(v*2),o),'scale('+mix(.4,1,v)+') rotate('+(j%2?2:-2)+'deg)');e.style.zIndex=6;}
 // 자막
 var ci3=-1;for(var j=0;j<T.length;j++)if(t>=T[j]-.05&&t<T[j]+D[j]+.35&&CAP[j])ci3=j;
 var cp=$('cap');cp.style.zIndex=7;
 if(ci3>=0){if(ci3!=lastCap){cp.innerHTML=CAP[ci3];lastCap=ci3;}var v=bk(p(t,T[ci3]-.05,.25));sh(cp,Math.min(cl(v*2),1-p(t,T[ci3]+D[ci3]+.2,.15)),'scale('+mix(.85,1,v)+')');}else sh(cp,0);
 // 플래시(전송·반전)
 var fl=Math.max(.0,.55*(1-p(t,EV.STING,.25))*(t>=EV.STING?1:0));$('fl').style.opacity=fl;$('fl').style.zIndex=8;
 // 엔딩
 var ev=eo(p(t,T[7]-.2,.4));sh($('end'),ev);$('end').style.zIndex=9;
 var ev2=bk(p(t,T[7]-.1,.4));sh($('endt'),cl(ev2*2),'scale('+mix(.8,1,ev2)+')');$('endt').style.zIndex=10;
 sh($('endq'),eo(p(t,T[7]+.6,.4)));$('endq').style.zIndex=10;
 $('ai').style.zIndex=11;
}'''
out('e12','#fff',body,js,T,D,E)
