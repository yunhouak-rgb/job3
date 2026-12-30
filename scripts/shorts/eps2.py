from toon import ep
from quizlib import quiz,row,L
SRC='<div style="font-size:34px;font-weight:600;color:#4a4d58;background:#ffffffd9;border-radius:14px;padding:6px 18px;white-space:nowrap">%s</div>'
T=lambda h,top,fs,a,b=None,m='up',**k:dict(h=h,c='b',s=L+f'top:{top}px;font-size:{fs}px;white-space:nowrap',a=a,m=m,**({'b':b} if b else {}),**k)
S=lambda h,top,a,b=None:dict(h=SRC%h,s=L+f'top:{top}px',a=a,m='up',**({'b':b} if b else {}))
C=lambda h,top,a,b,m='left',fx='pop',**k:dict(h=h,s=f'left:60px;top:{top}px;width:950px',a=a,b=b,m=m,fx=fx,**k)
SAY=lambda x,bg='#fff',fs=56:f'<div class=bx style="background:{bg};font-size:{fs}px;font-weight:800;line-height:1.4;letter-spacing:-.035em;border-radius:50px 50px 50px 12px">{x}</div>'
ST=lambda x,col,left,top,a,b,fx:dict(h=f'<div class=st style="color:{col}">{x}</div>',s=f'left:{left}px;top:{top}px;z-index:40',a=a,b=b,m='slam',r=-8,fx=fx)
R='#e2471f';G='#1f9d55'
K=lambda x:f'<span class=k>{x}</span>'
def duo(l,v1,v2,top,a,b,hot=False,m='left'):
    return C(f'<div class=bx style="display:flex;align-items:center;justify-content:space-between;padding:22px 44px;{"background:#ffe14d" if hot else ""}"><span class=b style="font-size:66px">{l}</span><span style="text-align:right"><span class=m style="font-size:40px;color:#4a4d58">{v1}</span><span class=b style="font-size:92px;margin-left:18px">{v2}</span></span></div>',top,a,b,m,['pop','boom'] if hot else 'pop')
# 1 연차 하루 차이
e=[T('딱 1년 채우고',160,124,0,2.6),T(K('퇴사')+'한다고요?',320,150,0,2.6,'pop',pulse=1.0),
 T('하루 차이로 연차가',150,104,2.8,8.2),duo('365일','최대','11일',310,3.4,8.2),duo('366일','최대','26일',520,4.7,8.2,True,'right'),
 C('<div class=b style="font-size:62px;text-align:center"><span class=hy>1년 다음 날, 15일이 새로 생깁니다</span></div>',722,6.0,8.2,'up'),
 T('못 쓴 연차는',170,112,8.4,12.0),T(K('돈으로')+' 받습니다',320,140,8.7,12.0,'slam',fx='boom'),
 T('하루 모자라면',150,112,12.2,15.8),C('<div class=bx style="text-align:center"><span class=b style="font-size:92px">364일 = 퇴직금 없음</span></div>',320,12.7,15.8,'slam',['boom','no']),S('회사 규정에 따로 정한 게 없을 때',560,13.6,15.8),
 T('사직서 날짜 쓰기 전에',150,96,16.0),T(K('입사일')+'부터 보세요',290,124,16.3,None,'slam',fx='boom'),S('5인 이상 회사 · 개근, 출근율 80% 이상 기준',520,17.0)]
ep('e21',19.4,[('w/g1.jpg',0,1),('w/h6.jpg',2.7,1),('w/g6.jpg',8.3,-1),('w/g4.jpg',12.1,1),('w/h1.jpg',15.9,1)],e,112,21)
# 2 최저임금
e=[T('1월 1일부터, 내 월급',160,104,0,2.6),T(K('최저임금')+'<br>넘을까요?',300,150,0,2.6,'pop',pulse=1.0),
 T('2027년 최저시급',150,112,2.8,6.6),duo('2026','','10,320원',310,3.3,6.6),duo('2027','','10,700원',520,4.3,6.6,True,'right'),
 T('한 달이면',150,112,6.8,10.4),T(K('2,236,300원'),300,160,7.2,10.4,'slam',fx=['boom','yes']),S('주 40시간 · 월 209시간 · 세전 · 주휴 포함',560,8.0,10.4),
 T('비교할 때 주의',150,112,10.6,16.6),C(row(1,'세전으로 비교','통장에 찍힌 금액이 아닙니다'),310,11.1,16.6),C(row(2,'식대는 넣고','매달 받는 식대·상여는 포함'),530,12.8,16.6,'right'),C(row(3,'야근수당은 빼고','연장·야간·휴일수당은 제외'),750,14.5,16.6,'left',['pop','boom']),
 T('1월 급여명세서',160,116,16.8),T(K('꼭 확인하세요'),310,140,17.1,None,'slam',fx='boom'),S('출처: 고용노동부 2027년 최저임금 고시',540,17.8)]
ep('e22',20.0,[('w/g1.jpg',0,1),('w/h5.jpg',2.7,1),('w/g6.jpg',6.7,-1),('w/h2.jpg',10.5,1),('w/h4.jpg',16.7,1)],e,116,22)
# 3 수습 OX
Q=lambda *a,**k:quiz(*a,**k)
e=Q('수습',1,0,'6개월 계약인데<br>수습이라 90%만?','X','1년 이상 계약만 가능','최저임금에서 깎을 때의 기준입니다',True,108)
e+=Q('수습',2,4.8,'수습 5개월 차도<br>90%만?','X','3개월까지만','4개월째부터 최저임금 100%')
e+=Q('수습',3,9.6,'수습 중에도<br>연차가 생긴다?','O','한 달 개근하면 1일','5인 이상 회사 기준')
e+=[T('2027년 수습 최저시급',170,96,14.6),T(K('9,630원'),310,190,14.9,None,'slam',fx='boom'),S('단순노무직은 수습이어도 10,700원',590,15.7)]
ep('e23',17.8,[('w/g2.jpg',0,1),('w/h2.jpg',4.75,-1),('w/h7.jpg',9.55,1),('w/h5.jpg',14.5,1)],e,114,23,(2.25,7.5,12.3))
# 4 사직서 사유
e=[T('회사가 나가라는데',160,112,0,2.7),T('사유는<br>'+K('개인 사정')+'으로<br>쓰라고요?',290,122,0,2.7,'pop',pulse=1.0),
 T('그대로 쓰면',150,112,2.9,6.8),C('<div class=bx style="text-align:center"><span class=b style="font-size:84px">스스로 그만둔 사람</span></div>',310,3.4,6.8,'slam','boom'),C('<div class=b style="font-size:72px;text-align:center"><span class=hy>실업급여가 막힐 수 있습니다</span></div>',570,4.7,6.8,'up'),
 T('사직 사유, 이렇게',150,108,7.0,11.8),C('<div class=bx style="font-size:60px;font-weight:800"><span style="position:relative;display:inline-block;color:#6a6d78">개인 사정으로 사직합니다<i class=sk style="position:absolute;left:0;top:50%;height:12px;background:#e2471f;border-radius:6px"></i></span></div>',320,7.4,11.8,strike=8.4),C('<div class=bx style="background:#ffe14d;font-size:66px;font-weight:900">회사의 권고에 따라 사직합니다</div>',520,8.9,11.8,'slam',['boom','yes']),
 T('서명 전에 확인할 것',150,104,12.0,17.6),C(row(1,'이직확인서의 퇴사 사유','회사가 고용센터에 내는 서류'),310,12.5,17.6),C(row(2,'위로금은 문서로','금액과 지급일까지'),530,14.1,17.6,'right'),C(row(3,'그 자리에서 서명 금지','검토할 시간을 달라고 하세요'),750,15.7,17.6,'left',['pop','boom']),
 T('사직서 한 줄이',160,116,17.8),T(K('몇 달 치 돈')+'입니다',310,136,18.1,None,'slam',fx='boom'),S('실업급여는 가입기간 등 다른 조건도 채워야 합니다',540,18.8)]
ep('e24',21.0,[('w/g4.jpg',0,1),('w/g2.jpg',2.8,-1),('w/h6.jpg',6.9,1),('w/h2.jpg',11.9,1),('w/g1.jpg',17.7,1)],e,108,24)
# 5 퇴사 통보
e=[T('퇴사 한 달 전 통보,',160,112,0,2.6),T(K('법으로')+'<br>정해졌을까요?',300,146,0,2.6,'pop',pulse=1.0),
 T('근로기준법에',170,124,2.8,5.4),ST('없습니다',R,300,400,3.4,5.4,['boom','no']),
 T('그래도 한 달을 잡는 이유',150,86,5.6,11.6),C(row(1,'계약서에 있을 수 있다','회사 규정의 통보 기한부터 확인'),300,6.1,11.6),C(row(2,'회사가 안 받아 주면','민법상 보통 한 달 뒤 효력'),520,7.9,11.6,'right'),C(row(3,'인수인계가 평판이 된다','다음 회사가 물어볼 수도 있습니다'),740,9.7,11.6,'left',['pop','boom']),
 T('말하는 순서',150,116,11.8,16.6),C('<div class=bx style="font-size:62px;font-weight:900;line-height:1.75">① 직속 상사에게 말로<br>② 사직서 내고 사본 저장<br>③ 인수인계 문서 만들기</div>',320,12.3,16.6,'right',['pop','yes']),
 T('동료에게는',160,120,16.8),T(K('맨 나중에'),310,170,17.1,None,'slam',fx='boom'),S('월급제는 효력이 생기는 날이 더 늦을 수 있습니다',580,17.9)]
ep('e25',20.0,[('w/g3.jpg',0,1),('w/g5.jpg',2.7,1),('w/h4.jpg',5.5,1),('w/h3.jpg',11.7,-1),('w/g1.jpg',16.7,1)],e,110,25,(3.5,))
# 6 주휴 OX
e=Q('주휴수당',1,0,'지각했으니까<br>주휴수당 없다?','X','지각은 결근이 아닙니다','늦은 시간만큼만 빠집니다',True,118)
e+=Q('주휴수당',2,4.8,'5인 미만 가게는<br>안 줘도 된다?','X','규모와 상관없습니다','작은 가게 알바도 받습니다')
e+=Q('주휴수당',3,9.6,'주 15시간 계약이면<br>받는다?','O','15시간부터 대상','그 주에 결근이 없어야 합니다',fs=104)
e+=[T('주휴수당 조건은 딱 둘',160,94,14.6),T(K('주 15시간'),290,150,14.9,None,'slam',fx='boom'),T(K('결근 없음'),490,150,15.4,None,'slam',fx='boom'),S('15시간은 계약서에 정한 시간 기준',740,16.1)]
ep('e26',18.0,[('w/g6.jpg',0,1),('w/g3.jpg',4.75,-1),('w/h5.jpg',9.55,1),('w/h1.jpg',14.5,1)],e,116,26,(2.25,7.5,12.3))
# 7 단점
e=[T('“단점이 뭔가요?”',160,122,0,2.6),T('이 답은 '+K('감점'),320,150,0,2.6,'pop',pulse=1.0),
 C(SAY('“너무 꼼꼼한 게<br>단점입니다”',fs=84),170,2.8,6.6,'pop'),ST('감점',R,640,430,3.9,6.6,['boom','no']),C('<div class=b style="font-size:66px"><span class=hy>장점 포장은 바로 보입니다</span></div>',660,4.8,6.6,'up'),
 T('이렇게 답하세요',150,112,6.8,10.2),C(row(1,'진짜 단점 1개','직무에 치명적이지 않은 것'),320,7.3,10.2),C(row(2,'고치는 행동 1개','지금 하고 있는 것으로'),550,8.6,10.2,'right',['pop','yes']),
 T('예를 들면',130,92,10.4,16.8),C(SAY('“일을 혼자 붙잡고<br>있는 편입니다.','#fff',62),260,10.8,16.8),C(SAY('그래서 요즘은 하루 한 번<br>진행 상황을 먼저 공유합니다.”','#ffe14d',62),535,12.8,16.8,'right',['pop','boom']),
 T('단점보다',160,120,17.0),T(K('고치는 중')+'인지',310,150,17.3,None,'slam',fx='boom'),T('그걸 봅니다',500,120,17.8)]
ep('e27',19.8,[('e13/img/s1.jpg',0,1),('e15/img/s3.jpg',2.7,-1),('e13/img/s4.jpg',6.7,1),('e15/img/s4.jpg',10.3,1),('e14/img/s4.jpg',16.9,1)],e,112,27,(4.0,))
# 8 희망연봉
e=[T('“희망연봉 얼마세요?”',160,104,0,2.7),T('먼저 말하면<br>'+K('손해')+'일까요?',300,142,0,2.7,'pop',pulse=1.0),
 T('제일 아쉬운 답',150,116,2.9,6.6),C(SAY('“회사 내규에<br>따르겠습니다”',fs=80),310,3.4,6.6,'pop'),C('<div class=b style="font-size:66px"><span class=hy>협상할 기회를 넘겨준 겁니다</span></div>',668,4.8,6.6,'up'),
 T('이 순서로 말하세요',150,104,6.8,11.0),C(row(1,'근거부터','직전 연봉, 맡을 일의 범위'),310,7.3,11.0),C(row(2,'숫자는 범위로','하나만 말하면 거기서 끝납니다'),530,8.5,11.0,'right'),C(row(3,'조율 가능하다고','마지막에 한마디'),750,9.7,11.0,'left',['pop','yes']),
 T('예를 들면',130,92,11.2,17.4),C(SAY('“직전 연봉 3,600만 원과<br>업무 범위를 고려해','#fff',62),260,11.6,17.4),C(SAY('3,900만~4,200만 원을<br>생각합니다. 조율 가능합니다.”','#ffe14d',62),535,13.6,17.4,'right',['pop','boom']),
 T('신입이라면',160,116,17.6),T(K('초봉부터')+'<br>물어보세요',310,144,17.9,None,'slam',fx='boom')]
ep('e28',20.4,[('e14/img/s3.jpg',0,1),('e14/img/s2.jpg',2.8,1),('w/h4.jpg',6.7,1),('e13/img/s4.jpg',11.1,1),('e14/img/s4.jpg',17.5,1)],e,110,28)
# 9 공백기
e=[T('“공백기에',160,130,0,2.6),T(K('뭐 하셨어요?')+'”',320,146,0,2.6,'pop',pulse=1.0),
 T('놀았는지 묻는 게',170,116,2.8,6.0),ST('아닙니다',R,300,350,3.4,6.0,['boom','no']),C('<div class=b style="font-size:70px"><span class=hy>지금 일할 준비가 됐는지</span> 봅니다</div>',640,4.3,6.0,'up'),
 T('답은 세 칸이면 됩니다',150,96,6.2,10.8),C(row(1,'한 일 1개','자격증, 알바, 돌봄, 회복 모두'),310,6.7,10.8),C(row(2,'얻은 것 1개','이 직무와 이어지는 것'),530,8.0,10.8,'right'),C(row(3,'지금 상태','바로 출근할 수 있다'),750,9.3,10.8,'left',['pop','yes']),
 T('예를 들면',130,92,11.0,17.4),C(SAY('“6개월간 카페에서 일하며<br>재고 엑셀을 직접 만들었습니다.','#fff',60),260,11.4,17.4),C(SAY('숫자로 관리하는 일이 맞았고,<br>바로 출근할 수 있습니다.”','#ffe14d',60),535,13.6,17.4,'right',['pop','boom']),
 T('사과하지 말고',160,118,17.6),T(K('설명하세요'),310,166,17.9,None,'slam',fx='boom')]
ep('e29',20.0,[('e13/img/s1.jpg',0,1),('e14/img/s2.jpg',2.7,1),('e14/img/s4.jpg',6.1,1),('e13/img/s4.jpg',10.9,1),('e15/img/s4.jpg',17.5,1)],e,108,29,(3.5,))
