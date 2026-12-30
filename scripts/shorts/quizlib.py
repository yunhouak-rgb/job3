RING='<svg width=230 height=230 viewBox="0 0 230 230"><circle cx=115 cy=115 r=96 fill="#fff" stroke="#17181d" stroke-width=7 /><circle class=g cx=115 cy=115 r=96 fill=none stroke="#e2471f" stroke-width=20 stroke-dasharray=603 transform="rotate(-90 115 115)"/><text x=115 y=152 text-anchor=middle font-size=108 font-weight=900 fill="#17181d">2</text></svg>'
L='left:60px;'
# ---------- e18 합격 신호 OX
def quiz(name,n,t,q,ans,big,small,first=False,fs=112):
    z=0 if first else 1;r=t+(.35 if first else .8);v=r+1.9;L2=t+4.75
    A=lambda x:t+x*z
    return [dict(h=f'<span class=k style="font-size:54px;padding:4px 28px 10px">{name} OX {n}/3</span>',s=L+'top:140px',a=A(.05),b=L2,m='left',**({} if first else {'fx':'pop'})),
     dict(h=q,c='b',s=L+f'top:250px;width:980px;font-size:{fs}px',a=A(.12),b=L2,m='up'),
     dict(h='<div class=ox style="color:#1f7ae0">O</div>',s='left:130px;top:570px',a=A(.35),b=L2,m='pop',**({'pulse':v} if ans=='O' else {'dim':v})),
     dict(h='<div class=ox style="color:#e2471f">X</div>',s='left:650px;top:570px',a=A(.45),b=L2,m='pop',**({'pulse':v} if ans=='X' else {'dim':v})),
     dict(h=RING,s='left:425px;top:605px',a=r,b=v,m='pop',ring=1.9),
     dict(h=f'<div class=bx style="text-align:center"><div class=b style="font-size:80px"><span class=hy>{big}</span></div><div class=m style="font-size:50px;margin-top:14px;color:#3c3f49">{small}</div></div>',s='left:60px;top:1450px;width:950px',a=v+.12,b=L2,m='slam',fx=['boom','yes' if ans=='O' else 'no'])]
row=lambda n,a,b:f'<div class=bx style="display:flex;align-items:center;gap:30px;padding:24px 36px"><span class=b style="font-size:84px;color:#e2471f">{n}</span><span><span class=b style="font-size:66px;display:block">{a}</span><span class=m style="font-size:42px;color:#4a4d58">{b}</span></span></div>'
