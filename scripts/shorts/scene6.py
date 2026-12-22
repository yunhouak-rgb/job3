import sys; sys.path.insert(0,'.')
from common import *
T,D,E=times('e6',[.3,.35,.3,.3,.35,.3,.3,1.4])
C=dict(cr='#faf8f2',rd='#ff4d2e',bl='#2f4bff',bk='#14161d',ye='#ffd21f',wh='#ffffff',gr='#9aa1a8')
def w(x,y,s,c,txt,f,extra=''): return (f'<div class="w" style="left:{x}px;top:{y}px;font-size:{s}px;color:{C[c]};{extra}">{txt}</div>',f)
S=lambda t:f'<s>{t}</s>'
SC=[
 (0,'cr',[w(84,470,58,'bk','<span class=yb>자소서 첫 문장</span>',-1,'font-weight:800'),w(70,600,200,'bk','이 문장,',-1),w(70,830,170,'rd','아직 쓰나요?',-1),w(84,1120,64,'gr','“열정을 가지고 최선을…”',-1,'font-weight:800')]),
 (1,'bk',[w(70,620,150,'wh','“열정을 가지고',0),w(70,820,150,'ye','최선을',.35),w(70,1000,150,'ye','다했습니다”',.5)]),
 (2,'rd',[w(80,500,110,'wh','면접관은 하루에',0),w(70,660,300,'bk','수십 개',.12),w(80,1040,110,'wh','이런 문장은',.55),w(80,1190,170,'bk','넘깁니다',.78)]),
 (3,'bl',[w(80,560,150,'wh',S('추상적인 말'),0),w(80,860,120,'wh','→',.45),w(80,1010,200,'ye','행동과 숫자',.55)]),
 (4,'cr',[w(80,460,150,'gr',S('열정'),0),w(80,700,150,'bk','3개월간',.25),w(80,880,150,'bk','도서관에서',.4),w(80,1060,170,'bl','파이썬 독학',.6)]),
 (5,'ye',[w(80,400,110,'bk',S('소통하는 리더십'),0),w(80,620,140,'bk','30명 의견',.3),w(80,790,140,'bk','표 1장으로',.45),w(70,1010,230,'rd','2주 → 하루',.72)]),
 (6,'bk',[w(80,540,120,'gr',S('많이'),0),w(80,690,230,'ye','30명',.12),w(80,1000,120,'gr',S('크게'),.5),w(80,1150,230,'ye','40%',.62)]),
 (7,'bl',[w(80,520,130,'wh',S('멋진 말'),0),w(80,760,130,'wh','말고',.18),w(80,980,150,'ye','설명할 수 있는',.45),w(80,1170,190,'ye','내 말로',.65)]),
]
css='''.sc{position:absolute;inset:0;visibility:hidden}.w{position:absolute;white-space:nowrap;font-weight:900;letter-spacing:-.055em;line-height:1;visibility:hidden}
.yb{background:#ffd21f;padding:6px 22px}s{text-decoration:none;position:relative}
s:after{content:"";position:absolute;left:-10px;top:52%;height:.16em;background:#ff4d2e;width:var(--k,0%)}'''
body='<style>'+css+'</style>'+''.join(f'<div id=c{i} class=sc style="background:{C[bg]}">'+''.join(h.replace('class="w"',f'class="w" data-f="{f}"') for h,f in el)+'</div>' for i,(ln,bg,el) in enumerate(SC))
L=[s[0] for s in SC]; DARK=[1,2,3,5,6,7]
js=f'''var L={L},DK={json.dumps([SC[i][1] in ('bk','rd','bl') for i in range(len(SC))])};var W=[...document.querySelectorAll('.sc')].map(s=>[...s.querySelectorAll('.w')]);
function seek(t){{var cur=0;
 for(var i=0;i<L.length;i++){{var a=i?T[L[i]]-.06:-9,b=i<L.length-1?T[L[i+1]]-.06:99,on=t>=a&&t<b;var c=document.getElementById('c'+i);sh(c,on?1:0);if(!on)continue;cur=i;
  var ln=L[i];W[i].forEach(e=>{{var f=+e.dataset.f,s=f<0?-9:(f==0?a:T[ln]+D[ln]*f),k=p(t,s,.14);sh(e,t>=s?1:0,'scale('+mix(1.18,1,eo(k))+') translateY('+mix(18,0,eo(k))+'px)');
   var st=e.querySelector('s');if(st)st.style.setProperty('--k',(i==0?0:110*eo(p(t,(f<0?-9:s)+.35,.25)))+'%');}});}}
 document.getElementById('ai').style.color=DK[cur]?'rgba(255,255,255,.7)':'rgba(0,0,0,.55)';
}}'''
out('e6','#faf8f2',body,js,T,D,E)
