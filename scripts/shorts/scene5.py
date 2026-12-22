import sys; sys.path.insert(0,'.')
from common import *
T,D,E=times('e5',[.3,.25,.4,.3,.35,.3,.3,.15,.5,1.4])
C=dict(cr='#faf8f2',rd='#ff4d2e',bl='#2f4bff',bk='#14161d',ye='#ffd21f',wh='#ffffff')
# 장면: (줄 번호, 배경, [(요소 html, 등장 비율)])
def w(x,y,s,c,txt,f,extra=''): return (f'<div class="w" style="left:{x}px;top:{y}px;font-size:{s}px;color:{C[c]};{extra}">{txt}</div>',f)
SC=[
 (0,'cr',[w(84,560,58,'bk','팀장이 묻습니다',-1,'font-weight:800'),w(70,680,210,'bk','다른 의견',-1),w(70,920,210,'rd','있습니까?',-1)]),
 (1,'bk',[w(80,520,200,'wh','조용한',0),w(80,740,200,'wh','회의실',.18),w(80,1040,150,'ye','다들',.55),w(80,1220,150,'ye','동의한 걸까?',.68)]),
 (2,'rd',[w(70,460,330,'wh','아니요',0,'transform-origin:20% 60%'),w(80,980,150,'bk','말하기가',.4),w(80,1170,170,'bk','<span class=hb>불편한</span> 것',.62)]),
 (3,'cr',[w(70,560,400,'bl','<span id=cnt>0</span>',0,'letter-spacing:-.07em'),w(80,1010,140,'bk','개가 넘는 팀',.35),w(84,1230,64,'bk','<span class=yb>구글이 분석</span>',.6),w(88,1400,32,'bk','출처: Google re:Work (2015)',.6,'font-weight:600;opacity:.55')]),
 (4,'bk',[w(84,360,64,'wh','잘하는 팀의 조건 5가지',0,'font-weight:800'),w(60,500,520,'ye','1',.35,'line-height:.9'),w(80,1050,200,'ye','심리적',.6),w(80,1270,220,'ye','안전감',.72),w(88,1560,32,'wh','출처: Google re:Work (2015)',.72,'font-weight:600;opacity:.55')]),
 (5,'bl',[w(80,560,240,'wh','말해도',0),w(80,830,240,'wh','괜찮다',.3),w(84,1170,84,'ye','<u>팀의 공유된 믿음</u>',.62)]),
 (6,'ye',[w(80,600,190,'bk','바꿀 건',0),w(80,860,230,'rd','질문',.55),w(80,1110,230,'rd','하나',.72)]),
 (7,'cr',[w(70,640,170,'bk','<s id=s1>다른 의견</s>',0),w(70,850,170,'bk','<s id=s2>있습니까?</s>',.15),w(84,1150,90,'rd','대신',.6)]),
 (8,'ye',[w(80,520,150,'bk','이 계획에서',0),w(80,720,170,'bk','가장 걱정되는',.3),w(80,940,200,'rd','점은',.62),w(80,1180,200,'rd','뭡니까?',.75)]),
 (9,'bk',[w(80,640,190,'wh','다음 회의,',0),w(80,900,190,'ye','바로',.38),w(80,1140,190,'ye','써 보세요',.55)]),
]
css='''.sc{position:absolute;inset:0;visibility:hidden}.w{position:absolute;white-space:nowrap;font-weight:900;letter-spacing:-.055em;line-height:1;visibility:hidden}
.hb{background:#14161d;color:#ff4d2e;padding:0 18px;border-radius:8px}.yb{background:#ffd21f;padding:6px 22px}
u{text-decoration:none;border-bottom:10px solid #ffd21f;padding-bottom:8px}s{text-decoration:none;position:relative}
s:after{content:"";position:absolute;left:-10px;top:54%;height:26px;background:#ff4d2e;width:var(--k,0%)}
#ai{color:#888}'''
body='<style>'+css+'</style>'+''.join(f'<div id=c{i} class=sc style="background:{C[bg]}">'+''.join(h.replace('class="w"',f'class="w" data-f="{f}"') for h,f in el)+'</div>' for i,(ln,bg,el) in enumerate(SC))
L=[s[0] for s in SC]
js=f'''var L={L};var W=[...document.querySelectorAll('.sc')].map(s=>[...s.querySelectorAll('.w')]);
function seek(t){{
 for(var i=0;i<L.length;i++){{var a=i?T[L[i]]-.06:-9,b=i<L.length-1?T[L[i+1]]-.06:99,on=t>=a&&t<b;var c=document.getElementById('c'+i);sh(c,on?1:0);if(!on)continue;
  var ln=L[i];W[i].forEach(e=>{{var f=+e.dataset.f,s=f<0?-9:(f==0?a:T[ln]+D[ln]*f),k=p(t,s,.14);sh(e,t>=s?1:0,'scale('+mix(1.18,1,eo(k))+') translateY('+mix(18,0,eo(k))+'px)');}});}}
 var n=document.getElementById('cnt');n.textContent=Math.round(180*eo(p(t,T[3],D[3]*.55)))+(t>T[3]+D[3]*.55?'+':'');
 ['s1','s2'].forEach((x,j)=>document.getElementById(x).style.setProperty('--k',(100*eo(p(t,T[7]+D[7]*(.42+j*.12),.22)))+'%'));
 document.getElementById('ai').style.color=(t>=T[1]-.06&&t<T[3]-.06)||(t>=T[4]-.06&&t<T[6]-.06)||t>=T[9]-.06?'rgba(255,255,255,.7)':'rgba(0,0,0,.55)';
}}'''
out('e5','#faf8f2',body,js,T,D,E)
