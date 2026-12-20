import re,html,os,sys,json
sys.path.insert(0,'/home/claude/work/autoimg')
from gen import *
R='/home/claude/work/job3-site'; A=R+'/assets/dangguel/'
def clean(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def fig(src,alt,cap): return f'<figure data-auto-img="1" style="margin:20px 0;"><img src="/assets/dangguel/{src}" alt="{html.escape(alt)}" loading="lazy" width="1080" style="width:100%;height:auto;border-radius:12px;border:1px solid var(--gray-100);"><figcaption style="font-size:.85rem;color:var(--text-muted,#888);text-align:center;margin-top:6px;">{html.escape(cap)}</figcaption></figure>\n'
def short(t,n=72):
    t=re.sub(r'^\s*([✓✔☑✅❌⚠️•·]\s*)?([①-⑳]|\d+[.)])?\s*','',clean(t))
    if len(t)<=n: return t
    k=max(t.rfind('. ',0,n),t.rfind('다.',0,n)+1)
    return t[:k+1] if k>25 else t[:n-1]+'…'
def process(slug,pi):
    p=f'{R}/blog/{slug}.html'; s=open(p,encoding='utf-8').read()
    if 'data-auto-img' in s: return 'skip'
    t=re.search(r'<title>([^<]*)',s).group(1).replace(' | 좋은 취업','')
    m=re.match(r'^(.*?)\s*\(([^()]*)\)\s*$',t)
    kw,sub=(m.group(1).strip().rstrip(','),m.group(2).strip()) if m else (t,'')
    ab=re.search(r'<div class="answer-box">(.*?)</div>',s,re.S)
    body_start=s.find('<div class="post-body">'); faq=s.find('<h2>자주 묻는 질문',body_start)
    out=[]
    # 1 title card after answer box
    title_card(A+f'auto-{slug}-1.webp',kw,sub,pi)
    cap1=f'{kw} — {sub}' if sub else kw
    # 2 answer points
    imgs=[('1',fig(f'auto-{slug}-1.webp',kw,cap1),ab.end() if ab else None)]
    if ab:
        txt=clean(re.sub(r'<b>핵심 답변</b>','',ab.group(1)))
        sents=[x.strip() for x in re.split(r'(?<=[다요])\.\s+',txt) if len(x.strip())>8][:3]
        sents=[x if x.endswith('.') else x+'.' for x in sents]
        if len(sents)>=2:
            points_card(A+f'auto-{slug}-2.webp',f'{kw} 핵심 정리',sents,pi+1)
            imgs.append(('2',fig(f'auto-{slug}-2.webp',f'{kw} 핵심 정리',f'{kw} 핵심 정리'),'h2#2'))
    # 3 table or list from body (skip toc)
    b=s[body_start:faq]
    toc=re.search(r'📑 목차.*?</ol>',b,re.S)
    bb=b[toc.end():] if toc else b
    off=body_start+(toc.end() if toc else 0)
    tm=re.search(r'<table.*?</table>',bb,re.S)
    lm=None
    for mm in re.finditer(r'<(ol|ul)[^>]*>(.*?)</\1>',bb,re.S):
        if 'related' in bb[max(0,mm.start()-200):mm.start()] or 'src-box' in bb[max(0,mm.start()-300):mm.start()]: continue
        lis=[clean(x) for x in re.findall(r'<li[^>]*>(.*?)</li>',mm.group(2),re.S)]
        if 3<=len(lis)<=7 and all(5<=len(x)<=160 for x in lis): lm=(mm,lis); break
    src=None
    if tm and (not lm or tm.start()<lm[0].start()):
        rows=[[clean(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',r,re.S)] for r in re.findall(r'<tr[^>]*>(.*?)</tr>',tm.group(0),re.S)]
        rows=[r for r in rows if r]
        if len(rows)>=3:
            h=[x for x in re.findall(r'<h2[^>]*>(.*?)</h2>',bb[:tm.start()],re.S)]
            head=clean(h[-1]) if h else f'{kw} 한눈에 보기'
            head=re.sub(r'^\d+\.\s*','',head)
            table_card(A+f'auto-{slug}-3.webp',head,[[short(c,40) for c in r] for r in rows],pi+2); src=('3',head,off+tm.end())
    if not src and lm:
        mm,lis=lm; h=re.findall(r'<h2[^>]*>(.*?)</h2>',bb[:mm.start()],re.S)
        head=re.sub(r'^\d+\.\s*','',clean(h[-1])) if h else f'{kw} 체크리스트'
        points_card(A+f'auto-{slug}-3.webp',head,[short(x,70) for x in lis[:5]],pi+2); src=('3',head,off+mm.end())
    if src:
        cap=f'{kw}: {src[1]}' if kw not in src[1] else src[1]
        imgs.append(('3',fig(f'auto-{slug}-3.webp',f'{kw} {src[1]}',cap),src[2]))
    # insert positions: resolve h2#2 -> before 2nd h2 in body after toc
    h2s=[m.start() for m in re.finditer(r'<h2',s[off:faq])]
    ins=[]
    for k,fg,pos in imgs:
        if pos=='h2#2': pos=off+h2s[1] if len(h2s)>1 else off+(h2s[0] if h2s else 0)
        elif k=='3':
            nxt=[off+h for h in h2s if off+h>pos]; pos=nxt[0] if nxt else faq
        ins.append((pos,fg))
    # avoid same position collisions
    ins.sort(key=lambda x:-x[0])
    used=set()
    for pos,fg in ins:
        if pos in used: continue
        used.add(pos); s=s[:pos]+'\n'+fg+s[pos:]
    open(p,'w',encoding='utf-8').write(s)
    return len(ins)
if __name__=='__main__':
    for i,sl in enumerate(sys.argv[1:]): print(sl,process(sl,i))
