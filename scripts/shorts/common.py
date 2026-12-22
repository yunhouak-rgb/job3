import re,json
S=open('/home/claude/work/yt/scene.html').read()
FONTS=''.join(re.findall(r'@font-face\{[^}]*\}',S))
PEN='<svg id=penv class=abs viewBox="0 0 86 560"><rect x="18" y="0" width="50" height="430" rx="16" fill="#23408e"/><rect x="18" y="330" width="50" height="70" fill="#1a3070"/><rect x="60" y="20" width="12" height="190" rx="6" fill="#dfe5f7"/><path d="M18 428 L68 428 L49 528 L37 528Z" fill="#dfe5f7"/><path d="M37 526 L49 526 L43 558Z" fill="#20222b"/></svg>'
CSS=FONTS+'''*{box-sizing:border-box;margin:0;padding:0;word-break:keep-all}body{width:1080px;height:1920px;overflow:hidden;font-family:P;color:#20222b}
.abs{position:absolute}#bg{inset:0}#penv{width:86px;height:560px;transform-origin:43px 556px}
.bub{left:70px;width:940px;border-radius:44px;padding:42px 52px;font-weight:800;line-height:1.42;letter-spacing:-.02em;box-shadow:0 18px 40px rgba(20,60,60,.16);background:#fff;font-size:58px}
.bub small{display:block;font-size:30px;font-weight:700;color:#7c8791;margin-bottom:8px;letter-spacing:0}.dark{background:#20222b;color:#fff;font-size:60px}.dark small{color:#ffd872}
.ttl{left:70px;top:190px;width:960px;font-weight:900;font-size:132px;line-height:1.18;letter-spacing:-.045em}.ttl em,.hl{font-style:normal;background:#20222b;color:#ffd872;padding:0 22px;border-radius:18px;margin-left:-8px}
.pen{font-family:Pen,PenK;color:#23408e;position:absolute;white-space:nowrap}
.box{width:940px;left:70px;background:#fff;border-radius:36px;padding:26px 46px;display:flex;align-items:center;gap:34px;font-size:58px;font-weight:900;letter-spacing:-.03em;box-shadow:0 18px 40px rgba(20,60,60,.16)}.box i{font-style:normal;flex:none;width:86px;height:86px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:48px}
.cta{left:70px;top:210px;width:940px;font-weight:900;font-size:108px;line-height:1.2;letter-spacing:-.045em}.cta p{font-size:50px;font-weight:700;letter-spacing:-.02em;margin-top:34px;line-height:1.5}
#ai{left:74px;top:74px;font-size:25px;font-weight:600;opacity:.62}
mark{color:inherit;background:none;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 6px;margin:0 -6px}'''
JS='''var $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),p=(t,s,d)=>cl((t-s)/d),eo=x=>1-Math.pow(1-x,3),bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2),mix=(a,b,k)=>a+(b-a)*k;
function sh(e,o,tr){e.style.opacity=o;e.style.visibility=o>0.001?'visible':'hidden';e.style.transform=tr||'none';}
function kar(s,k){var ws=s.split(' '),n=s.replace(/ /g,'').length,c=0;return ws.map(w=>{var on=k*n>=c;c+=w.length;return '<span style="opacity:'+(on?1:.16)+'">'+w+'</span>';}).join(' ');}
function mk(c,k,h){return '<mark style="background:linear-gradient(90deg,'+c+' '+k*100+'%,transparent '+k*100+'%)">'+h+'</mark>';}
function io(t,a,b){return Math.min(cl(bk(p(t,a,.4))*2),1-eo(p(t,b,.22)));}
var _l;function pen(x,y,r,s){_l=_l||[x,y,r];_l=[mix(_l[0],x,s),mix(_l[1],y,s),mix(_l[2],r,s)];var e=$('penv');e.style.left=(_l[0]-43)+'px';e.style.top=(_l[1]-556)+'px';e.style.transform='rotate('+_l[2]+'deg)';}'''
def times(d,gap):
    L=json.load(open(f'{d}/lines.json')); t=.15; T=[]
    for l,g in zip(L,gap): T.append(round(t,3)); t+=l['d']+g
    json.dump({'T':T,'END':round(t,2),'D':[l['d'] for l in L]},open(f'{d}/time.json','w')); print(T,round(t,2)); return T,[l['d'] for l in L],round(t,2)
def out(d,bg,body,js,T,D,E):
    open(f'{d}/scene.html','w').write('<!doctype html><meta charset=utf-8><style>'+CSS+f'#bg{{background:{bg}}}</style><div id=bg class=abs></div>'+body+'<div id=ai class=abs>음성은 AI로 만들었습니다</div><script>'+JS+f'var T={T},D={D},END={E};'+js+'seek(0);</script>')
