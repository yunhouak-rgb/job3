import re,sys,json,html,subprocess
exec(open('/home/claude/work/tools4/up.py').read().split('# ================= 디데이')[0])
R='/home/claude/work/job3-site/'
p=R+'scripts/embed_build.py';b=open(p).read()
b=re.sub(r"\('severance'.*?\),\n",'',b)
for k,v in {'dday':760,'word-count':920,'neis-byte-counter':910,'career-length':720,'annual-leave':980,'salary':1060,'unemployment-benefit':1500,'weekly-holiday-pay':870}.items(): b=re.sub(r"(\('"+k+r"'.*,)\d+\)",lambda m:m.group(1)+str(v)+')',b)
b=b.replace("calc=m[i:j].strip()","calc=re.sub(r'<p class=\"emb-l\">.*?</p>','',m[i:j],flags=re.S).strip()",1) if 'emb-l' not in b else b
open(p,'w').write(b)
ns={'__name__':'x'};exec(b,ns);TOOLS=ns['TOOLS']
import os
for f in ('embed/severance.html',):
    if os.path.exists(R+f): os.remove(R+f)
# 도구 페이지 링크
for slug,name,a,z,ht in TOOLS:
    s=load(slug)
    if 'class="emb-l"' in s: continue
    k=s.index('tool-hero__title',s.index('<main'));i=s.index(a,k);j=s.index(z,i)
    s=s[:j]+f'<p class="emb-l" style="margin:14px 0 26px"><a href="/tools/embed#{slug}" style="color:var(--pt,#2f54d8);text-decoration:underline;text-underline-offset:3px">내 블로그에 이 계산기 넣기</a></p>\n'+s[j:]
    save(slug,s)
F=[('네이버 블로그에도 넣을 수 있나요?','글 안에 계산기를 직접 넣을 수는 없습니다. 네이버 스마트에디터 ONE은 HTML 작성을 지원하지 않기 때문입니다. 주소를 붙여 넣어 링크로 연결하세요.'),
('퍼간 계산기에 광고가 나오나요?','광고와 방문 추적 코드를 모두 뺐습니다. 아래쪽에 계산 기준을 볼 수 있는 링크 한 줄만 있습니다.'),
('법이나 요율이 바뀌면 다시 퍼가야 하나요?','다시 퍼갈 필요가 없습니다. 원본 계산기를 고치면 이미 넣어 둔 계산기에도 바뀐 내용이 나옵니다.'),
('입력한 내용이 어딘가로 전송되나요?','전송되지 않습니다. 모든 계산은 보는 사람의 브라우저 안에서 끝납니다.')]
s=load('neis-byte-counter')
s=re.sub(r'<p class="emb-l".*?</p>\n?','',s,flags=re.S)
T='블로그 위젯용 계산기 퍼가기 (디데이·글자수·연봉 계산기)';D='디데이, 글자수, 연봉, 연차 계산기를 내 블로그나 홈페이지에 넣는 코드입니다. 코드를 복사해 붙여 넣으면 바로 작동하고, 요율이 바뀌면 자동으로 반영됩니다.'
s=meta(s,T,D,'블로그 계산기 퍼가기','계산기를 고르고 코드를 복사해 글에 붙여 넣으세요. 광고 없이 계산기만 나옵니다.','블로그 계산기 퍼가기',F)
s=s.replace('https://jobok.co.kr/tools/neis-byte-counter','https://jobok.co.kr/tools/embed')
s=re.sub(r'(<meta name="keywords" content=")[^"]*',r'\1블로그 위젯, 디데이 위젯, 계산기 위젯, 티스토리 계산기, 노션 위젯',s,count=1)
s=re.sub(r'(<div class="tool-hero__label">)[^<]*',r'\1블로그 도구',s,count=1)
opts=''.join(f'<option value="{x[0]}" data-h="{x[4]}">{x[1]}</option>' for x in TOOLS)
code=lambda x:f'<iframe src="https://jobok.co.kr/embed/{x[0]}" title="{x[1]}" width="100%" height="{x[4]}" style="border:0;max-width:720px" loading="lazy"></iframe>'
new=f'''<div class="t4"><label>계산기<select id="eK" class="tool-input" style="margin:6px 0 0;height:50px">{opts}</select></label>
<label style="display:block;margin-top:16px">퍼가기 코드<textarea id="eC" readonly style="min-height:120px;margin-top:6px;font-size:.95rem;word-break:break-all">{html.escape(code(TOOLS[0]))}</textarea></label>
<div style="display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;margin-top:12px"><button type="button" id="eB" style="border:0;border-radius:14px;min-height:50px;padding:0 24px;background:#2f54d8;color:#fff;font-family:inherit;font-size:1rem;font-weight:600;cursor:pointer">코드 복사</button><button class="lb" type="button" id="eU">주소만 복사</button><span id="eM" aria-live="polite" style="color:#4b5571"></span></div></div>
<h2 style="font-size:1.2rem;font-weight:700;margin:30px 0 10px">이렇게 보입니다</h2>
<iframe id="eF" src="/embed/{TOOLS[0][0]}" title="{TOOLS[0][1]}" height="{TOOLS[0][4]}" style="border:0;width:100%;max-width:720px;display:block"></iframe>
<div class="tool-seo"><section class="ab" id="ab"><h2>블로그마다 어떻게 넣나요?</h2><p><strong>티스토리와 워드프레스는 코드를, 노션은 주소를, 네이버 블로그는 링크를 씁니다.</strong></p><table><thead><tr><th>서비스</th><th style="text-align:left">넣는 방법</th></tr></thead><tbody><tr><td>티스토리</td><td style="text-align:left;white-space:normal;font-weight:400">글쓰기에서 HTML 블록(또는 HTML 모드)을 열고 코드를 붙여 넣습니다.</td></tr><tr><td>워드프레스</td><td style="text-align:left;white-space:normal;font-weight:400">'사용자 정의 HTML' 블록에 코드를 붙여 넣습니다.</td></tr><tr><td>노션</td><td style="text-align:left;white-space:normal;font-weight:400">'임베드' 블록에 '주소만 복사'로 받은 주소를 넣습니다.</td></tr><tr><td>네이버 블로그</td><td style="text-align:left;white-space:normal;font-weight:400">글에 HTML을 넣을 수 없어 도구 주소를 링크로 붙입니다.</td></tr></tbody></table></section>
<h2>높이가 맞지 않으면</h2><p>코드의 <strong>height</strong> 숫자를 바꾸면 됩니다. 기본값은 휴대폰 화면에서 결과까지 보이는 높이이고, 넘치는 부분은 계산기 안에서 스크롤됩니다. 화면이 넓은 블로그라면 100~200 정도 줄여도 됩니다.</p>
<h2>어떤 글에 넣으면 좋은가요?</h2><ul><li><strong>시험·자격증 글:</strong> 디데이 계산기로 남은 날을 바로 보여 줍니다.</li><li><strong>자소서·생기부 글:</strong> 글자수 세기와 나이스 바이트 계산기를 예시문 아래에 둡니다.</li><li><strong>연봉·퇴사 글:</strong> 연봉 실수령액, 연차, 실업급여, 주휴수당 계산기를 설명 옆에 둡니다.</li></ul>
{faqh(F)}
<h2>원본 도구</h2><p>{' · '.join(f'<a href="/tools/{x[0]}">{x[1]}</a>' for x in TOOLS)}</p></div>'''
s=body(s,new)
i=s.rindex('<script>\n(function(){');j=s.index('</script>',i)+9;s=s[:i]+'''<script>
(function(){
var $=function(i){return document.getElementById(i);},k=$('eK');
function ev(h){try{gtag('event','embed_copy',{tool:k.value,how:h});}catch(e){}}
function set(){var o=k.options[k.selectedIndex],h=o.dataset.h;$('eC').value='<iframe src="https://jobok.co.kr/embed/'+k.value+'" title="'+o.text+'" width="100%" height="'+h+'" style="border:0;max-width:720px" loading="lazy"></iframe>';$('eF').height=h;$('eF').title=o.text;$('eF').src='/embed/'+k.value;$('eM').textContent='';}
function cp(t,m){function old(){$('eC').focus();$('eC').select();$('eM').textContent='코드를 선택했습니다. 복사해 주세요.';}if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){$('eM').textContent=m;},old);else old();}
k.onchange=set;$('eB').onclick=function(){cp($('eC').value,'코드를 복사했습니다.');ev('code');};$('eU').onclick=function(){cp('https://jobok.co.kr/embed/'+k.value,'주소를 복사했습니다.');ev('url');};
function hash(){var h=location.hash.slice(1);if(h&&[].some.call(k.options,function(o){return o.value===h;})){k.value=h;set();}}
addEventListener('hashchange',hash);hash();
})();
</script>'''+s[j:]
assert 'nK' not in s[s.index('<main'):]
save('embed',s)
# 허브, 사이트맵, llms, 헤더
t=open(R+'tools.html').read()
if '/tools/embed' not in t:
    t=t.replace('"position": 36, "name": "나이스 바이트 계산기", "url": "https://jobok.co.kr/tools/neis-byte-counter"}','"position": 36, "name": "나이스 바이트 계산기", "url": "https://jobok.co.kr/tools/neis-byte-counter"}, {"@type": "ListItem", "position": 37, "name": "블로그 계산기 퍼가기", "url": "https://jobok.co.kr/tools/embed"}',1)
    a='<li><a href="/tools/career-length">';k=t.index(a);e=t.index('</ul>',k);t=t[:e]+'<li><a href="/tools/embed">블로그 계산기 퍼가기</a></li>'+t[e:]
    open(R+'tools.html','w').write(t)
m=open(R+'sitemap.xml').read()
if '/tools/embed<' not in m:
    m=m.replace('</urlset>','  <url>\n    <loc>https://jobok.co.kr/tools/embed</loc>\n    <lastmod>2026-12-29</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n</urlset>');open(R+'sitemap.xml','w').write(m)
l=open(R+'llms.txt').read()
if '/tools/embed' not in l:
    n=next(x for x in l.split('\n') if 'tools/neis-byte-counter' in x);l=l.replace(n,n+'\n- [블로그 계산기 퍼가기](https://jobok.co.kr/tools/embed): 디데이·글자수·연봉 등 계산기를 블로그와 홈페이지에 넣는 코드');open(R+'llms.txt','w').write(l)
h=open(R+'_headers').read()
if '/embed/*' not in h: open(R+'_headers','w').write(h.rstrip('\n')+'\n\n/embed/*\n  ! X-Frame-Options\n  X-Robots-Tag: noindex\n')
