import sys; sys.path.insert(0,'.')
from common import *
T,D,E=times('e7',[.35,.3,.25,.35,.3,.3,.35,1.5])
C=dict(cr='#faf8f2',rd='#ff4d2e',bl='#2f4bff',bk='#14161d',ye='#ffd21f',wh='#ffffff',gr='#9aa1a8')
def w(x,y,s,c,txt,f,extra=''): return (f'<div class="w" style="left:{x}px;top:{y}px;font-size:{s}px;color:{C[c]};{extra}">{txt}</div>',f)
S=lambda t:f'<s>{t}</s>'
SQ=lambda c:'<i style="display:inline-block;width:150px;height:150px;margin-right:24px;background:'+c+';border:9px solid #14161d;box-sizing:border-box;vertical-align:middle"></i>'
SC=[
 (0,'cr',[w(84,430,58,'bk','<span class=yb>취업 준비 40문항 진단</span>',-1,'font-weight:800'),w(70,600,160,'bk','“자소서',-1),w(70,790,160,'bk','열 번 고쳤는데',-1),w(70,980,160,'rd','또 떨어졌어요”',-1)]),
 (1,'bk',[w(80,560,130,'wh','막힌 곳이',0),w(80,740,190,'ye',S('자소서'),.25),w(80,990,150,'wh','아닐 수도',.6)]),
 (2,'bl',[w(80,560,130,'wh','취업 준비는',0),w(70,740,420,'ye','5칸',.45)]),
 (3,'cr',[w(90,360,120,'bk','<span style="color:#2f4bff">①</span> 자기 이해',0),w(90,560,120,'bk','<span style="color:#2f4bff">②</span> 기업·직무',.18),w(90,760,120,'bk','<span style="color:#2f4bff">③</span> 자소서',.38),w(90,960,120,'bk','<span style="color:#2f4bff">④</span> 면접',.55),w(90,1160,120,'rd','<span style="color:#2f4bff">⑤</span> 멘탈',.75)]),
 (4,'rd',[w(80,420,0,'wh',SQ('#ffd21f')+SQ('#ffd21f')+SQ('#ffd21f')+SQ('#ff4d2e')+SQ('#ffd21f'),0,'font-size:10px;line-height:0'),w(80,700,120,'wh','한 칸이 비면',.05),w(80,900,150,'bk','같은 데서',.55),w(80,1090,190,'bk','막힙니다',.75)]),
 (5,'ye',[w(80,520,150,'bk',S('고치기')+' 전에',0),w(80,760,170,'bk','어디가',.35),w(70,970,150,'rd','비었는지부터',.55)]),
 (6,'bk',[w(80,430,260,'ye','40문항',0),w(80,760,260,'wh','10분',.2),w(84,1100,80,'wh','점수 + 먼저 채울 칸',.6,'font-weight:800')]),
 (7,'bl',[w(84,560,80,'ye','<span style="background:#ffd21f;color:#14161d;padding:6px 22px">취업 준비도 진단</span>',0,'font-weight:800'),w(80,720,170,'wh','프로필',.2),w(80,900,200,'wh','링크 ↗',.45)]),
]
css='''.sc{position:absolute;inset:0;visibility:hidden}.w{position:absolute;white-space:nowrap;font-weight:900;letter-spacing:-.055em;line-height:1;visibility:hidden}
.yb{background:#ffd21f;padding:6px 22px}s{text-decoration:none;position:relative}
s:after{content:"";position:absolute;left:-10px;top:52%;height:.16em;background:#ff4d2e;width:var(--k,0%)}'''
body='<style>'+css+'</style>'+''.join(f'<div id=c{i} class=sc style="background:{C[bg]}">'+''.join(h.replace('class="w"',f'class="w" data-f="{f}"') for h,f in el)+'</div>' for i,(ln,bg,el) in enumerate(SC))
L=[s[0] for s in SC]; 
js=f'''var L={L},DK={json.dumps([SC[i][1] in ('bk','rd','bl') for i in range(len(SC))])};var W=[...document.querySelectorAll('.sc')].map(s=>[...s.querySelectorAll('.w')]);
function seek(t){{var cur=0;
 for(var i=0;i<L.length;i++){{var a=i?T[L[i]]-.06:-9,b=i<L.length-1?T[L[i+1]]-.06:99,on=t>=a&&t<b;var c=document.getElementById('c'+i);sh(c,on?1:0);if(!on)continue;cur=i;
  var ln=L[i];W[i].forEach(e=>{{var f=+e.dataset.f,s=f<0?-9:(f==0?a:T[ln]+D[ln]*f),k=p(t,s,.14);sh(e,t>=s?1:0,'scale('+mix(1.18,1,eo(k))+') translateY('+mix(18,0,eo(k))+'px)');
   var st=e.querySelector('s');if(st)st.style.setProperty('--k',(110*eo(p(t,(f<0?-9:s)+.35,.25)))+'%');}});}}
 document.getElementById('ai').style.color=DK[cur]?'rgba(255,255,255,.7)':'rgba(0,0,0,.55)';
}}'''
out('e7','#faf8f2',body,js,T,D,E)
