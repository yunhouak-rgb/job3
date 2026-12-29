import re,os,hashlib,glob
S='/home/claude/work/job3-site/';os.chdir(S)
v=open('/home/claude/work/re/v3.css',encoding='utf-8').read();M={}
for n in('site','blog'):
    old=[f for f in glob.glob(f'assets/{n}.*.css')]
    cur=re.search(rf'/assets/{n}\.([0-9a-f]+)\.css',open('tools.html' if n=='site' else 'blog/cover-letter-length.html',encoding='utf-8').read()).group(0)
    t=open(cur[1:],encoding='utf-8').read();t=t.split('\n/* ===== v3 ')[0]+v
    t=t.replace("'IBM Plex Sans KR','Noto Sans KR'","'Pretendard Variable',Pretendard,'Noto Sans KR'")
    h=hashlib.md5(t.encode()).hexdigest()[:8];new=f'/assets/{n}.{h}.css';open(new[1:],'w',encoding='utf-8').write(t);M[cur]=new
F='<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" />'
HB={'career':('y','pen'),'tests':('c','watch'),'tools':('s','box'),'labor':('s','box'),'cover-letter':('y','pen'),'interview':('g','mic'),'company-analysis':('b','calendar')}
n=0
for f in glob.glob('**/*.html',recursive=True):
    if f.startswith('latpeed-assets'):continue
    s=o=open(f,encoding='utf-8').read()
    for a,b in M.items(): s=s.replace(a,b)
    s=re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com" />\s*','<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />\n  ',s)
    s=re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin />\s*','',s)
    s=re.sub(r'<link href="https://fonts\.googleapis\.com/css2\?family=IBM\+Plex[^>]*>',F,s)
    s=s.replace("'IBM Plex Sans KR'","'Pretendard Variable',Pretendard")
    k=f[:-5]
    if k in HB and 'hb__o' not in s:
        c,ob=HB[k]
        s=re.sub(r'<div class="hub-header"[^>]*><div class="container">',f'<div class="hub-header hb hb--{c}"><img class="hb__o" src="/assets/home/kv-{ob}.webp" width="350" height="350" alt=""><div class="container">',s,count=1)
        assert 'hb__o' in s,f
    if s!=o: open(f,'w',encoding='utf-8').write(s);n+=1
print(n,M)
