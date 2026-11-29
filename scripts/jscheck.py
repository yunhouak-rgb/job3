import re,subprocess,glob,sys
bad={}
for f in sorted(glob.glob('**/*.html',recursive=True)):
    s=open(f,encoding='utf-8').read()
    for i,m in enumerate(re.finditer(r'<script(?![^>]*(?:src=|ld\+json))[^>]*>(.*?)</script>',s,flags=re.S)):
        open('/tmp/sc.js','w').write(m.group(1))
        r=subprocess.run(['node','--check','/tmp/sc.js'],capture_output=True,text=True)
        if r.returncode: bad.setdefault(f,[]).append(r.stderr.split('\n')[1][:160])
for f,v in bad.items(): print(f,len(v),v[0][:160])
print('TOTAL',len(bad))
