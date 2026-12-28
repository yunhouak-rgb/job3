import sys,json; sys.path.insert(0,'/home/claude/work/yt')
from common import *
T=[0,3.2,8.0,13.6,19.2]; D=[3.2,4.8,5.6,5.6,4.8]; E=24.0
json.dump({'T':T,'D':D,'END':E},open('e16/time.json','w'))
M=['1월','2월','3월','4월','5월','6월','7월','8월','9월','10월','11월','12월']
css='''.s{visibility:hidden}
#hook{left:70px;top:300px;width:940px;font-weight:900;font-size:136px;line-height:1.16;letter-spacing:-.05em}
#hook b{background:#20222b;color:#ffd872;padding:0 22px;border-radius:20px}
#hsub{left:70px;top:820px;width:940px;font-size:56px;font-weight:700;color:#5b6270;line-height:1.45}
#cal{left:70px;top:520px;width:940px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
#cal div{height:200px;border-radius:30px;background:#fff;box-shadow:0 14px 30px rgba(30,30,60,.08);display:flex;align-items:center;justify-content:center;font-size:64px;font-weight:900;color:#9aa0ab;transition:none}
#cal div.on{color:#20222b}
.h2{left:70px;top:230px;width:940px;font-size:86px;font-weight:900;line-height:1.2;letter-spacing:-.04em}
.h2 small{display:block;font-size:44px;font-weight:700;color:#7c8791;margin-bottom:14px;letter-spacing:0}
.list{left:70px;top:620px;width:940px}
.row{display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:30px;padding:34px 46px;margin-bottom:24px;font-size:58px;font-weight:900;box-shadow:0 14px 30px rgba(30,30,60,.08)}
.row span{font-size:52px;color:#c0573d;font-weight:800}
.src{left:70px;top:1660px;width:940px;font-size:30px;color:#8a909a;font-weight:600;line-height:1.5}
#cta{left:70px;top:360px;width:940px;font-weight:900;font-size:118px;line-height:1.18;letter-spacing:-.05em}
#cta b{background:#20222b;color:#ffd872;padding:0 20px;border-radius:20px}
#cta p{font-size:56px;font-weight:700;color:#3a3f4b;line-height:1.5;margin-top:46px;letter-spacing:-.02em}
#pill{left:70px;top:1260px;width:940px;text-align:center;background:#ffd872;border-radius:40px;padding:40px;font-size:62px;font-weight:900}
#bar{left:0;top:0;height:10px;background:#20222b}'''
up=[('롯데','3월 4일~'),('삼성','3월 10~17일'),('SK하이닉스','3월 10~23일'),('CJ','3월 18일~4월 1일'),('기아','4월 1~13일')]
dn=[('SK하이닉스','8월 20~26일'),('LG전자','8월 24일~9월 13일'),('현대자동차','9월 1~14일'),('포스코','9월 1~16일'),('삼성','9월 8~15일')]
row=lambda r,i,k:f'<div class=row id={k}{i}>{r[0]}<span>{r[1]}</span></div>'
body='<style>'+css+'</style><div class=abs id=bar></div>'
body+='<div class="abs s" id=hook>합격운<br>좋은 달,<br><b>따로 있습니다</b></div><div class="abs s" id=hsub>인사팀 달력으로 보면 답이 나옵니다</div>'
body+='<div class="abs s h2" id=h1><small>2026년 대기업 공채 접수</small>크게 두 번 몰립니다</div><div class="abs s" id=cal>'+''.join(f'<div id=m{i}>{m}</div>' for i,m in enumerate(M))+'</div>'
body+='<div class="abs s h2" id=h2><small>상반기 · 2026년 실제 접수</small>3월에 시작합니다</div><div class="abs s list" id=l2>'+''.join(row(r,i,'u') for i,r in enumerate(up))+'</div>'
body+='<div class="abs s h2" id=h3><small>하반기 · 2026년 실제 접수</small>8월 말~9월입니다</div><div class="abs s list" id=l3>'+''.join(row(r,i,'d') for i,r in enumerate(dn))+'</div>'
body+='<div class="abs s src" id=src>출처: 각 기업 발표·대학 취업지원센터 공지·언론 보도(2026). 2027년 일정은 발표 전</div>'
body+='<div class="abs s" id=cta>그럼<br><b>내 합격운</b><br>좋은 달은?<p>생년월일로 보는 2027 합격 달력<br>지금 공채 달력과 같이 보세요</p></div><div class="abs s" id=pill>프로필 링크에서 무료로 →</div>'
js='''function win(t,a,b){return Math.min(a<=0.01?1:eo(p(t,a,.35)),1-eo(p(t,b-.3,.3)));}
function seek(t){
 var h=win(t,0,T[1]); sh($('hook'),h,'translateY('+(1-h)*0+'px)'); sh($('hsub'),1-eo(p(t,T[1]-.3,.3)));
 var c=win(t,T[1],T[2]); sh($('h1'),c,'translateY('+(1-eo(p(t,T[1],.35)))*40+'px)'); sh($('cal'),c);
 for(var i=0;i<12;i++){var e=$('m'+i),on=(i==2||i==8),k=on?bk(p(t,T[1]+1.2+(i==8?.6:0),.4)):0;
   e.className=on&&k>0?'on':''; e.style.background=on?'rgba(255,216,114,'+cl(k)+')':'#fff'; e.style.transform='scale('+(on?mix(1,1.12,cl(k)):1)+')';
   e.style.opacity=on?1:mix(1,.45,cl(p(t,T[1]+1.2,.5)));}
 for(var s=2;s<=3;s++){var a=T[s],b=s==3?T[4]:T[3],v=win(t,a,b);sh($('h'+s),v,'translateY('+(1-eo(p(t,a,.35)))*40+'px)');sh($('l'+s),v);
   for(var i=0;i<5;i++){var r=$((s==2?'u':'d')+i),k=bk(p(t,a+.5+i*.45,.35));r.style.opacity=cl(k*2);r.style.transform='translateX('+(1-cl(k))*-80+'px)';}}
 sh($('src'),win(t,T[2],T[4]));
 var z=eo(p(t,T[4],.4)); sh($('cta'),z,'translateY('+(1-z)*40+'px)'); var q=bk(p(t,T[4]+1.4,.45)); sh($('pill'),cl(q*2),'scale('+mix(.85,1,q)+')');
 $('bar').style.width=(1080*cl(t/END))+'px';
}'''
out('e16','#fdf6ec',body,js,T,D,E)
s=open('e16/scene.html').read().replace('<div id=ai class=abs>음성은 AI로 만들었습니다</div>',''); open('e16/scene.html','w').write(s)
