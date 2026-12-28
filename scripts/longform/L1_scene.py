import json,re
S=open('/home/claude/work/yt/scene.html').read()
FONTS=''.join(re.findall(r'@font-face\{[^}]*\}',S))
q=json.load(open('/home/claude/work/yt/L1/time.json')); T,D,E=q['T'],q['D'],q['END']
SEC=[
 dict(img=1,no='',title='인사팀은<br>무슨 일을 할까?',chips=['채용','교육','평가','보상','노무','조직문화'],cap=['인사팀은 대체 무슨 일을 할까요?','사람 뽑는 곳, 월급 주는 곳. 둘 다 맞습니다.','그런데 그게 전부는 아닙니다.','오늘은 인사 업무를 여섯 가지로 정리해 보겠습니다.']),
 dict(img=2,no='01',title='채용',chips=['필요한 인력 정하기','공고 · 서류 · 면접','온보딩(적응 돕기)'],cap=['첫째, 채용입니다.','어떤 사람이 필요한지 정하고, 공고를 내고,','서류와 면접을 거쳐 사람을 뽑습니다.','뽑는 것만큼 중요한 게,','들어온 사람이 빨리 적응하도록 돕는 온보딩입니다.']),
 dict(img=3,no='02',title='교육',chips=['신입사원 교육','승진자 · 리더십 교육','인력개발(HRD)'],cap=['둘째, 교육입니다.','신입사원 교육, 승진자 교육, 리더십 교육처럼,','직원이 성장하도록 돕는 일입니다.','인력개발, HRD라고도 부릅니다.']),
 dict(img=4,no='03',title='평가',chips=['성과 기준 정하기','평가 운영','승진 · 보상과 연결'],cap=['셋째, 평가입니다.','누가 어떤 성과를 냈는지 기준을 정하고 평가해서,','그 결과를 승진과 보상에 연결합니다.','가장 어려운 건, 공정하다는 믿음을 지키는 일입니다.']),
 dict(img=5,no='04',title='보상',chips=['급여 · 성과급','복리후생 설계','정확한 지급'],cap=['넷째, 보상입니다.','급여와 성과급, 복리후생을 설계하고 지급합니다.','월급날 숫자 하나가 틀리면, 신뢰가 한 번에 흔들립니다.']),
 dict(img=6,no='05',title='노무',chips=['근로계약','근태 · 휴가','노동법 준수'],cap=['다섯째, 노무입니다.','근로계약, 근태와 휴가, 노동법을 지키는 일까지.','회사와 직원 사이의 규칙을 관리합니다.']),
 dict(img=7,no='06',title='인사기획 ·<br>조직문화',chips=['조직 설계','퇴사 이유 살피기','일하기 좋은 환경'],cap=['여섯째, 인사기획과 조직문화입니다.','조직을 어떻게 꾸릴지 정하고,','사람들이 왜 떠나는지 살피고,','일하기 좋은 환경을 만듭니다.']),
 dict(img=1,no='',title='정리하면',chips=['입사','성장','인정','퇴사'],flow=True,cap=['정리하면, 인사팀은 사람이 회사에 들어와서,','성장하고, 인정받고, 떠날 때까지의','모든 과정을 다룹니다.','회사가 작으면, 한 사람이 이 여섯 가지를 다 맡기도 합니다.']),
 dict(img=7,no='',title='궁금한 건<br>댓글로',chips=[],cap=['인사 직무가 궁금한 분은, 댓글로 질문을 남겨 주세요.']),
]
css=FONTS+'''*{box-sizing:border-box;margin:0;padding:0;word-break:keep-all}body{width:1920px;height:1080px;overflow:hidden;font-family:P;color:#20222b;background:#fdf6ec}
.abs{position:absolute}.im{left:0;top:0;width:1920px;height:1080px;object-fit:cover;visibility:hidden}
#ai{left:46px;top:34px;font-size:20px;font-weight:600;opacity:.55;z-index:20}
.no{left:100px;top:200px;font-size:40px;font-weight:900;color:#fff;background:#e2471f;border-radius:16px;padding:6px 20px;visibility:hidden;z-index:5}
.tt{left:100px;top:260px;width:600px;font-size:100px;font-weight:900;line-height:1.1;letter-spacing:-.05em;visibility:hidden;z-index:5}
.chs{left:100px;top:540px;width:600px;z-index:5}
.ch{display:flex;align-items:center;gap:22px;font-size:40px;font-weight:800;letter-spacing:-.03em;margin-bottom:22px;visibility:hidden}
.ch i{flex:none;width:18px;height:18px;border-radius:50%;background:#e2471f}
.grid .ch{display:inline-flex;margin-right:18px;background:#fff;border:5px solid #20222b;border-radius:22px;padding:12px 26px;box-shadow:6px 7px 0 #20222b;font-size:36px}
.grid .ch i{display:none}
.flow{display:flex;align-items:center;gap:14px}.flow .ch{background:#fff;border:5px solid #20222b;border-radius:22px;padding:10px 16px;box-shadow:6px 7px 0 #20222b;margin:0;font-size:34px}.flow .ch i{display:none}.arr{font-size:40px;font-weight:900;color:#e2471f;visibility:hidden}
#cap{left:0;width:1920px;bottom:46px;text-align:center;z-index:10}
#cap span{display:inline-block;background:rgba(32,34,43,.86);color:#fff;font-size:42px;font-weight:700;padding:12px 30px;border-radius:14px;letter-spacing:-.02em}
#bar{left:0;top:0;height:8px;background:#e2471f;z-index:20}'''
body=''.join(f'<img class="abs im" id=i{k} src="img/s{k}.jpg">' for k in range(1,8))
for n,s in enumerate(SEC):
    body+=f'<div class="abs no" id=no{n}>{s["no"]}</div>' if s['no'] else ''
    body+=f'<div class="abs tt" id=tt{n}>{s["title"]}</div>'
    cls='flow' if s.get('flow') else ('grid' if n==0 else '')
    inner=''
    for j,c in enumerate(s['chips']):
        if s.get('flow') and j: inner+=f'<span class=arr id=ar{n}_{j}>→</span>'
        inner+=f'<div class=ch id=c{n}_{j}><i></i>{c}</div>'
    body+=f'<div class="abs chs {cls}" id=cs{n}>{inner}</div>'
body+='<div class=abs id=cap><span id=capt></span></div><div class=abs id=bar></div><div class=abs id=ai>이미지·음성은 AI로 만들었습니다</div>'
# 자막 타이밍: 섹션 길이를 글자 수 비례로 배분
CAPS=[]
for n,s in enumerate(SEC):
    L=[len(c.replace(' ','')) for c in s['cap']]; tot=sum(L); t=T[n]
    for c,l in zip(s['cap'],L):
        d=D[n]*l/tot; CAPS.append([round(t,2),round(t+d,2),c]); t+=d
SD=[dict(img=s['img'],nc=len(s['chips']),no=bool(s['no']),flow=bool(s.get('flow'))) for s in SEC]
js='''var $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,s,d)=>cl((t-s)/d),eo=x=>1-Math.pow(1-x,3),bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),mix=(a,b,k)=>a+(b-a)*k;
function sh(e,o,tr){if(!e)return;e.style.opacity=o;e.style.visibility=o>0.001?'visible':'hidden';e.style.transform=tr||'none';}
var T=%s,D=%s,E=%s,SD=%s,CAPS=%s,lastCap=-1;
function sec(t){var s=0;for(var i=0;i<T.length;i++)if(t>=T[i]-.45)s=i;return s;}
function seek(t){
 var s=sec(t),st=T[s]-.45,u=t-st,img=SD[s].img,pimg=s?SD[s-1].img:img;
 for(var k=1;k<=7;k++){var e=$('i'+k);
  if(k==img){var f=(s==0||pimg==img)?1:eo(p(u,0,.5)),z=1.04+.04*cl((t-st)/14);e.style.zIndex=2;sh(e,f,'scale('+z+')');e.style.transformOrigin='70%% 50%%';}
  else if(k==pimg&&u<.5){e.style.zIndex=1;sh(e,1,'scale(1.08)');}
  else sh(e,0);}
 for(var n=0;n<SD.length;n++){var on=(n==s),a=T[n]-.2,out=(n+1<T.length?T[n+1]-.5:E);
  var v=on?Math.min(n==0?1:eo(p(t,a,.45)),1-p(t,out,.3)):0;
  sh($('tt'+n),v,'translateY('+(n==0?0:(1-eo(p(t,a,.45)))*30)+'px)');
  if(SD[n].no)sh($('no'+n),v,'scale('+mix(.6,1,bk(p(t,a-.1,.4)))+')');
  var nc=SD[n].nc;for(var j=0;j<nc;j++){var cj=a+.9+j*(SD[n].flow?1.2:Math.min(1.6,(D[n]-1.5)/Math.max(nc,1)));
   var w=on?Math.min(bk(p(t,cj,.4)),1-p(t,out,.3)):0;sh($('c'+n+'_'+j),cl(w*2),'translateX('+(1-eo(p(t,cj,.4)))*-40+'px)');
   if(SD[n].flow&&j)sh($('ar'+n+'_'+j),cl(w*2));}
 }
 var c=-1;for(var i=0;i<CAPS.length;i++)if(t>=CAPS[i][0]&&t<CAPS[i][1]+.15)c=i;
 if(c!=lastCap){$('capt').textContent=c>=0?CAPS[c][2]:'';$('cap').style.visibility=c>=0?'visible':'hidden';lastCap=c;}
 $('bar').style.width=(1920*cl(t/E))+'px';
}
seek(0);'''%(T,D,E,json.dumps(SD),json.dumps(CAPS,ensure_ascii=False))
open('/home/claude/work/yt/L1/scene.html','w').write('<!doctype html><meta charset=utf-8><style>'+css+'</style>'+body+'<script>'+js+'</script>')
print(len(CAPS))
