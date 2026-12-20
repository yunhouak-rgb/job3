import re,html,os,sys
from PIL import Image, ImageDraw, ImageFont
S=2; W=1080*S
FP='/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
_fc={}
def f(sz,w='Bold'):
    k=(sz,w)
    if k not in _fc: _fc[k]=ImageFont.truetype(FP%w,int(sz*S),index=1)
    return _fc[k]
INK='#3F3A4A'; SUB='#837A8F'
PAL=[('#FFF4E6','#FDE3C2','#E6F2E9','#D98A2B'),('#EEF5FF','#D9E8FB','#FCE9F1','#4F7FC6'),('#F3FBF6','#D5F0E2','#FFF1D6','#3F8A6B'),('#FBF2FA','#F3DDF0','#E8F1FF','#B0588F'),('#F6F3FF','#E4DCFA','#FFF0E0','#7B5CC4'),('#FFF7F0','#FFE3D3','#E7F4FA','#C9663F')]
CH=['#F7B8C8','#FCE7A6','#BFE6D8','#C9DEF7','#DCCFF3','#FFD3B8']
def P(*a): return tuple(int(x*S) for x in a)
def wrap(d,t,font,maxw):
    lines=[];cur=''
    for ch in t:
        if d.textlength(cur+ch,font=font)>maxw*S and cur:
            # break at last space if possible
            k=cur.rfind(' ')
            if k>len(cur)*0.5: lines.append(cur[:k]); cur=cur[k+1:]+ch
            else: lines.append(cur); cur=ch
        else: cur+=ch
    if cur: lines.append(cur.strip())
    return lines
def sparkle(d,x,y,r,c):
    d.polygon([P(x,y-r),P(x+r*.3,y-r*.3),P(x+r,y),P(x+r*.3,y+r*.3),P(x,y+r),P(x-r*.3,y+r*.3),P(x-r,y),P(x-r*.3,y-r*.3)],fill=c)
def ctext(d,y,t,sz,w,fill,maxw=860,lh=1.3):
    ft=f(sz,w); ls=wrap(d,t,ft,maxw)
    for i,l in enumerate(ls): d.text(P(540,y+i*sz*lh),l,font=ft,fill=fill,anchor='mm')
    return len(ls)
def new(bg): im=Image.new('RGB',(W,W),bg); return im,ImageDraw.Draw(im)
def save(im,path):
    im=im.resize((1080,1080),Image.LANCZOS)
    im.save(path,'WEBP',quality=86,method=5) if path.endswith('.webp') else im.save(path)
def title_card(path,kw,sub,pi):
    bg,b1,b2,acc=PAL[pi%len(PAL)]
    im,d=new(bg)
    d.ellipse(P(-240,640,560,1440),fill=b1); d.ellipse(P(660,-240,1340,440),fill=b2)
    for x,y,r,c in [(150,150,26,CH[0]),(930,600,20,CH[2]),(140,640,16,CH[4]),(940,900,24,CH[1])]: sparkle(d,x,y,r,c)
    d.rounded_rectangle(P(80,220,1000,820),radius=60*S,fill='#FFFFFF')
    ft=f(92,'Black'); ls=wrap(d,kw,ft,800)
    sz=92 if len(ls)<=2 else 76
    ft=f(sz,'Black'); ls=wrap(d,kw,ft,800)[:3]
    tot=len(ls)*sz*1.25; y0=470-tot/2+sz/2
    for i,l in enumerate(ls): d.text(P(540,y0+i*sz*1.25),l,font=ft,fill=INK,anchor='mm')
    d.rounded_rectangle(P(440,y0+len(ls)*sz*1.25-20,640,y0+len(ls)*sz*1.25-8),radius=6*S,fill=acc)
    if sub: ctext(d,y0+len(ls)*sz*1.25+50,sub,36,'Medium',SUB,780)
    save(im,path)
def points_card(path,head,items,pi,note=None):
    bg,b1,b2,acc=PAL[pi%len(PAL)]
    im,d=new(bg)
    n=ctext(d,95,head,50,'Black',INK,920)
    y=95+n*65+50
    avail=1030-y-(60 if note else 10)
    # measure
    fsz=42 if len(items)<=3 else (38 if len(items)<=4 else 33)
    for _ in range(6):
        ft=f(fsz,'Medium'); hs=[]
        for t in items: hs.append(max(1,len(wrap(d,t,ft,780)))*fsz*1.35+44)
        if sum(hs)+16*(len(items)-1)<=avail: break
        fsz-=3
    gap=28 if sum(hs)+28*(len(items)-1)<=avail else 16
    tot=sum(hs)+gap*(len(items)-1)
    y=y+max(0,(avail-tot)/2)
    for i,(t,h) in enumerate(zip(items,hs)):
        d.rounded_rectangle(P(70,y,1010,y+h),radius=30*S,fill='#FFFFFF')
        d.ellipse(P(95,y+h/2-30,155,y+h/2+30),fill=CH[i%len(CH)]); d.text(P(125,y+h/2),str(i+1),font=f(30,'Black'),fill=INK,anchor='mm')
        ls=wrap(d,t,ft,780); yy=y+h/2-(len(ls)-1)*fsz*1.35/2
        for j,l in enumerate(ls): d.text(P(185,yy+j*fsz*1.35),l,font=ft,fill=INK,anchor='lm')
        y+=h+gap
    if note: ctext(d,1040,note,28,'Bold',acc,940)
    save(im,path)
def table_card(path,head,rows,pi):
    bg,b1,b2,acc=PAL[pi%len(PAL)]
    im,d=new(bg)
    n=ctext(d,95,head,50,'Black',INK,920)
    y=95+n*65+40
    hdr,body=rows[0],rows[1:7]
    nc=min(3,len(hdr)); hdr=hdr[:nc]; body=[r[:nc]+['']*(nc-len(r[:nc])) for r in body]
    cw=[940/nc]*nc
    if nc==2: cw=[380,560]
    if nc==3: cw=[300,320,320]
    fsz=36 if len(body)<=4 else 31
    ft=f(fsz,'Medium'); fb=f(fsz,'Bold')
    def rowh(r,fo): return max(len(wrap(d,c,fo,cw[k]-40)) for k,c in enumerate(r))*fsz*1.3+40
    hh=rowh(hdr,fb); hs=[rowh(r,ft) for r in body]
    while hh+sum(hs)+12*len(body)>1040-y and fsz>20:
        fsz-=2; ft=f(fsz,'Medium'); fb=f(fsz,'Bold'); hh=rowh(hdr,fb); hs=[rowh(r,ft) for r in body]
    def draw(r,yy,h,fo,fill):
        d.rounded_rectangle(P(70,yy,1010,yy+h),radius=26*S,fill=fill); x=70
        for k,c in enumerate(r):
            ls=wrap(d,c,fo,cw[k]-40); y0=yy+h/2-(len(ls)-1)*fsz*1.3/2
            for j,l in enumerate(ls): d.text(P(x+cw[k]/2,y0+j*fsz*1.3),l,font=fo,fill=INK if fo is ft or k else INK,anchor='mm')
            x+=cw[k]
    tot=hh+sum(hs)+12*len(body); y=y+max(0,(1040-y-tot)/2)
    draw(hdr,y,hh,fb,b1); y+=hh+12
    for r,h in zip(body,hs): draw(r,y,h,ft,'#FFFFFF'); y+=h+12
    save(im,path)
