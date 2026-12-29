import re,glob,hashlib,os
os.chdir('/home/claude/work/job3-site')
v=open('/home/claude/work/re/v3.css',encoding='utf-8').read()
allh=[f for f in glob.glob('**/*.html',recursive=True) if not f.startswith('latpeed-assets')]
for n in('site','blog'):
    ref=re.search(rf'/assets/{n}\.[0-9a-f]+\.css',open('tools.html' if n=='site' else 'blog/cover-letter-length.html',encoding='utf-8').read()).group(0)
    t=open(ref[1:],encoding='utf-8').read().split('\n/* ===== v3 ')[0]+v
    h=hashlib.md5(t.encode()).hexdigest()[:8];new=f'/assets/{n}.{h}.css';open(new[1:],'w',encoding='utf-8').write(t)
    for f in allh:
        s=open(f,encoding='utf-8').read();o=re.sub(rf'/assets/{n}\.[0-9a-f]+\.css',new,s)
        if o!=s:open(f,'w',encoding='utf-8').write(o)
    for g in glob.glob(f'assets/{n}.*.css'):
        if '/'+g!=new and g!='assets/'+n+('.98b826bc.css' if n=='site' else '.b119e21d.css') and not re.search('6d494159|eb28f4fb',g): os.remove(g)
    print(new)
