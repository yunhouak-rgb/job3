import re,glob,os
os.chdir('/home/claude/work/job3-site')
E='(?:[🛒✦📅📝🏆🎤🧧🔮🔧🎁🔥🧭🔍📄📢🎯🩺🗓✍🔁💬🔗📑🛠📣📩🧩💼❄📈🔒💡🤝💻👥📊🎨🏭⏱🎪📌📚💰🧮🧾📋📎🗂🖨⚠🗣📤🃏📥🖼]\ufe0f?)'
n=0;left={}
for f in [x for x in glob.glob('**/*.html',recursive=True) if not x.startswith('latpeed')]+['/home/claude/work/re/index.before3.html']:
    s=o=open(f,encoding='utf-8').read()
    i=s.find('<body');a,b=s[:i],s[i:]
    b=re.sub(r'\s*<span class="kf-icon">[^<]*</span>','',b)
    b=re.sub(rf'<(div|span|i)([^>]*)>\s*{E}\s*</\1>','',b)
    b=re.sub(rf'(?<=>)\s?{E}\s*(?=[^<\s]|<b|<strong)','',b)
    b=re.sub(rf"(?<=['\"`]){E}\s+(?=[가-힣A-Z'])",'',b)
    s=a+b
    if s!=o: open(f,'w',encoding='utf-8').write(s);n+=1
    for m in re.findall(E,b): left[f]=left.get(f,0)+1
print(n,sum(left.values()));print(sorted(left.items(),key=lambda x:-x[1])[:25])
