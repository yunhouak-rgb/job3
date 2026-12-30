from toon import ep
RING='<svg width=230 height=230 viewBox="0 0 230 230"><circle cx=115 cy=115 r=96 fill="#fff" stroke="#17181d" stroke-width=7 /><circle class=g cx=115 cy=115 r=96 fill=none stroke="#e2471f" stroke-width=20 stroke-dasharray=603 transform="rotate(-90 115 115)"/><text x=115 y=152 text-anchor=middle font-size=108 font-weight=900 fill="#17181d">2</text></svg>'
L='left:60px;'
# ---------- e18 합격 신호 OX
def quiz(n,t,q,ans,big,small,first=False,fs=112):
    z=0 if first else 1;r=t+(.35 if first else .8);v=r+1.9;L2=t+4.75
    A=lambda x:t+x*z
    return [dict(h=f'<span class=k style="font-size:54px;padding:4px 28px 10px">합격 신호 OX {n}/3</span>',s=L+'top:140px',a=A(.05),b=L2,m='left',**({} if first else {'fx':'pop'})),
     dict(h=q,c='b',s=L+f'top:250px;width:980px;font-size:{fs}px',a=A(.12),b=L2,m='up'),
     dict(h='<div class=ox style="color:#1f7ae0">O</div>',s='left:130px;top:570px',a=A(.35),b=L2,m='pop',**({'pulse':v} if ans=='O' else {'dim':v})),
     dict(h='<div class=ox style="color:#e2471f">X</div>',s='left:650px;top:570px',a=A(.45),b=L2,m='pop',**({'pulse':v} if ans=='X' else {'dim':v})),
     dict(h=RING,s='left:425px;top:605px',a=r,b=v,m='pop',ring=1.9),
     dict(h=f'<div class=bx style="text-align:center"><div class=b style="font-size:80px"><span class=hy>{big}</span></div><div class=m style="font-size:50px;margin-top:14px;color:#3c3f49">{small}</div></div>',s='left:60px;top:1450px;width:950px',a=v+.12,b=L2,m='slam',fx=['boom','yes' if ans=='O' else 'no'])]
e=quiz(1,0,'면접관이 계속 웃었다<br>합격일까?','X','원래 그렇게 진행합니다','모든 지원자에게 똑같이 웃습니다',True,102)
e+=quiz(2,4.8,'면접이 예정보다<br>길어졌다','X','순서와 시간대 때문','길다고 붙은 게 아닙니다')
e+=quiz(3,9.6,'“언제부터 출근<br>가능하세요?”','O','조금은 의미 있습니다','단, 모두에게 묻는 회사도 있습니다')
e+=[dict(h='신호 찾지 말고',c='b',s=L+'top:170px;font-size:100px',a=14.6,m='up'),
    dict(h='<span class=k>받은 질문</span>을<br>적어 두세요',c='b',s=L+'top:300px;font-size:128px',a=14.8,m='slam',fx='boom'),
    dict(h='다음 면접에 또 나옵니다',c='m',s=L+'top:640px;font-size:64px',a=15.5,m='up',fx='pop')]
ep('e18',17.6,[('e13/img/s4.jpg',0,1),('e14/img/s3.jpg',4.75,-1),('e13/img/s1.jpg',9.55,1),('e14/img/s4.jpg',14.5,1)],e,114,3,(2.25,7.5,12.3))
# ---------- e19 2주째 연락 없음
MSG='안녕하세요. 12월 15일 마케팅 직무 면접에 참석한 김지원입니다.\\n면접 결과 안내 일정을 여쭙고자 연락드렸습니다.\\n바쁘신 중에 확인 부탁드립니다. 감사합니다.'.replace('\\n','\n')
row=lambda n,a,b:f'<div class=bx style="display:flex;align-items:center;gap:30px;padding:24px 36px"><span class=b style="font-size:84px;color:#e2471f">{n}</span><span><span class=b style="font-size:66px;display:block">{a}</span><span class=m style="font-size:42px;color:#4a4d58">{b}</span></span></div>'
e=[dict(h='면접 본 지 2주,',c='b',s=L+'top:160px;font-size:112px',a=0,b=2.7,m='up'),
   dict(h='연락 없으면<br><span class=k>탈락</span>일까요?',c='b',s=L+'top:300px;font-size:142px;white-space:nowrap',a=0,b=2.7,m='pop',pulse=1.0),
   dict(h='<div class=bx style="border-radius:50px;font-size:54px;font-weight:800;padding:26px 44px">새 메시지 <span style="color:#e2471f">0</span></div>',s='left:560px;top:1010px',a=.6,b=2.7,m='pop',fx='pop',r=4),
   dict(h='늦다 = 탈락',c='b',s=L+'top:200px;font-size:140px;white-space:nowrap',a=2.85,b=4.6,m='up'),
   dict(h='<div class=st style="color:#e2471f">아닙니다</div>',s='left:330px;top:440px',a=3.45,b=4.6,m='slam',r=-8,fx=['boom','no']),
   dict(h='늦어지는 진짜 이유',c='b',s=L+'top:150px;font-size:104px;white-space:nowrap',a=4.75,b=10.5,m='up'),
   dict(h=row(1,'아직 면접이 남았다','다 끝나야 비교를 시작합니다'),s='left:60px;top:330px;width:950px',a=5.2,b=10.5,m='left',fx='pop'),
   dict(h=row(2,'결재가 안 끝났다','임원 승인, 인원 확정, 예산'),s='left:60px;top:560px;width:950px',a=6.8,b=10.5,m='right',fx='pop'),
   dict(h=row(3,'1순위의 답을 기다린다','내가 예비 순위일 수도 있습니다'),s='left:60px;top:790px;width:950px',a=8.4,b=10.5,m='left',fx=['pop','boom']),
   dict(h='답답하면<br><span class=k>이대로 보내세요</span>',c='b',s=L+'top:140px;font-size:112px;white-space:nowrap',a=10.7,b=17.6,m='slam',fx='boom'),
   dict(h=f'<div style="background:#f1f3f8;border:9px solid #17181d;border-radius:60px;padding:40px 40px 56px;box-shadow:12px 14px 0 #17181d;height:860px"><div style="text-align:center;font-weight:800;font-size:44px;color:#4a4d58;margin-bottom:34px">채용 담당자</div><div style="background:#2f6fe4;color:#fff;border-radius:44px 44px 10px 44px;padding:36px 42px;font-weight:600;font-size:52px;line-height:1.5;letter-spacing:-.03em;margin-left:50px" data-t="{MSG}"></div></div>',s='left:70px;top:480px;width:940px',a=11.1,b=17.6,m='up',type=3.6,fx='pop'),
   dict(h='보내는 때는',c='b',s=L+'top:160px;font-size:104px',a=17.8,m='up'),
   dict(h='<span class=k>발표일 1주 뒤</span><br>평일에 한 번만',c='b',s=L+'top:300px;font-size:124px;white-space:nowrap',a=18.0,m='slam',fx='boom'),
   dict(h='합격 여부 말고 일정을 물어보세요',c='m',s=L+'top:640px;font-size:58px',a=18.9,m='up',fx='pop')]
ep('e19',21.4,[('e14/img/s1.jpg',0,1),('e14/img/s2.jpg',2.75,-1),('e15/img/s1.jpg',4.65,1),('e14/img/s1.jpg',10.6,-1),('e14/img/s4.jpg',17.7,1)],e,108,5,(3.55,))
# ---------- e20 최종면접 탈락
chk=lambda x:f'<div class=bx style="padding:20px 40px;font-size:64px;font-weight:900;white-space:nowrap"><span style="color:#1f9d55">통과</span> {x}</div>'
e=[dict(h='최종면접 탈락,',c='b',s=L+'top:160px;font-size:118px;white-space:nowrap',a=0,b=2.6,m='up'),
   dict(h='<span class=k>실력 탓</span><br>아닌 이유',c='b',s=L+'top:310px;font-size:152px;white-space:nowrap',a=0,b=2.6,m='pop',pulse=.9),
   dict(h=chk('서류'),s=L+'top:180px',a=2.8,b=6.0,m='left',fx='yes'),dict(h=chk('실무면접'),s=L+'top:340px',a=3.3,b=6.0,m='left',fx='yes'),
   dict(h='일할 능력은 <span class=hy>이미 확인</span>됐습니다',c='b',s=L+'top:540px;font-size:72px;white-space:nowrap',a=4.0,b=6.0,m='up'),
   dict(h='그럼 왜 떨어질까?',c='b',s=L+'top:150px;font-size:110px;white-space:nowrap',a=6.15,b=12.6,m='slam',fx='boom'),
   dict(h=row(1,'더 맞는 사람이 있었다','가장 흔합니다. 비교에서 밀린 것'),s='left:60px;top:330px;width:950px',a=6.9,b=12.6,m='left',fx='pop'),
   dict(h=row(2,'붙여도 안 올 것 같았다','임원이 가장 경계하는 것'),s='left:60px;top:560px;width:950px',a=8.7,b=12.6,m='right',fx='pop'),
   dict(h=row(3,'어디나 통하는 지원동기','회사 이름만 바꿔도 말이 됩니다'),s='left:60px;top:790px;width:950px',a=10.5,b=12.6,m='left',fx=['pop','boom']),
   dict(h='바꿀 건 하나,<br><span class=k>지원동기</span>',c='b',s=L+'top:150px;font-size:128px;white-space:nowrap',a=12.8,b=18.2,m='slam',fx='boom'),
   dict(h='<div class=bx style="font-size:56px;font-weight:800;line-height:1.35"><span style="position:relative;display:inline-block;color:#6a6d78">귀사의 비전에 공감해<i class=sk style="position:absolute;left:0;top:50%;height:12px;background:#e2471f;border-radius:6px"></i></span></div>',s='left:60px;top:560px;width:950px',a=13.6,b=18.2,m='left',strike=14.6,fx='pop'),
   dict(h='<div class=bx style="background:#ffe14d;font-size:60px;font-weight:900;line-height:1.35">이 회사에만 있는 사실 1개<br>+ 내 경험 1개</div>',s='left:60px;top:740px;width:950px',a=15.0,b=18.2,m='slam',fx=['boom','yes']),
   dict(h='최종까지 갔다면',c='b',s=L+'top:170px;font-size:108px;white-space:nowrap',a=18.4,m='up'),
   dict(h='<span class=k>거의 다 왔습니다</span>',c='b',s=L+'top:310px;font-size:122px;white-space:nowrap',a=18.7,m='slam',fx='boom'),
   dict(h='지원을 멈추는 게 가장 큰 손해입니다',c='m',s=L+'top:530px;font-size:56px;white-space:nowrap',a=19.5,m='up',fx='pop')]
ep('e20',22.0,[('e14/img/s1.jpg',0,1),('e13/img/s4.jpg',2.7,1),('e14/img/s2.jpg',6.05,-1),('e15/img/s3.jpg',12.7,1),('e14/img/s4.jpg',18.3,1)],e,110,9)
