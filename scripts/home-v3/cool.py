import re,colorsys,os
os.chdir('/home/claude/work/job3-site')
F=['tools/job-saju','tools/new-year-job-luck-2027','tools/job-fortune','tools/interview-review','tools/new-year-fortune-2027','tools/ilju-calculator','tools/zodiac-calculator','aptitude','ncs','diagnosis','personality-test','job-test','tools/mbti-job']
FX={'#1c2142':'#131b36','#2d2553':'#1b2a5e','#41294f':'#2b4494','#3a2f63':'#24367a'}
def h(m):
    c=m.group(1).lower()
    if c in FX: return FX[c]
    if len(c)==4: c='#'+''.join(x*2 for x in c[1:])
    r,g,b=[int(c[i:i+2],16)/255 for i in(1,3,5)];H,L,S=colorsys.rgb_to_hls(r,g,b)
    if not(18/360<=H<=66/360 and S>.06): return m.group(1)
    if L<.5: return '#2f54d8' if S>.4 else '#46506f'
    S=min(S,.72)*.9
    r,g,b=colorsys.hls_to_rgb(225/360,L,S);return '#%02x%02x%02x'%tuple(round(x*255) for x in(r,g,b))
for f in F:
    p=f+'.html'
    if not os.path.exists(p): continue
    s=o=open(p,encoding='utf-8').read()
    s=re.sub(r'background:linear-gradient\(135deg,#f6dfae,#d6a65a\)(!important)?;color:#1c2142',lambda m:'background:#2f54d8'+(m.group(1) or '')+';color:#fff',s)
    s=s.replace('rgba(214,166,90,','rgba(47,84,216,')
    s=re.sub(r"(?<=[:\s,(])(#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3})(?![0-9a-zA-Z])",h,s)
    s=s.replace('dashed','solid')
    if s!=o: open(p,'w',encoding='utf-8').write(s);print(f)
