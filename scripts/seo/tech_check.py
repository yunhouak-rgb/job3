import re,os,json,collections,html
from concurrent.futures import ThreadPoolExecutor
import urllib.request,urllib.error
U=re.findall(r'<loc>([^<]+)',open('sitemap.xml').read())
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
op=urllib.request.build_opener(NR)
def g(u):
    import time;t=time.time()
    try:
        r=op.open(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; Yeti/1.1; +http://naver.me/spd)'}),timeout=25);b=r.read();return u,r.status,len(b),time.time()-t,r.headers.get('x-robots-tag'),b.decode('utf-8','ignore')
    except urllib.error.HTTPError as e: return u,e.code,0,0,e.headers.get('location'),''
    except Exception as e: return u,str(e)[:40],0,0,None,''
with ThreadPoolExecutor(12) as ex: R=list(ex.map(g,U))
print('상태',collections.Counter(r[1] for r in R));[print(r[:5]) for r in R if r[1]!=200][:10]
T=collections.defaultdict(list);D=collections.defaultdict(list);iss=collections.defaultdict(list)
L=collections.defaultdict(set)
for u,st,n,t,x,s in R:
    if st!=200: continue
    p=u.replace('https://jobok.co.kr','') or '/'
    ti=html.unescape((re.search(r'<title>([^<]*)',s) or [0,''])[1]);T[ti].append(p)
    de=(re.search(r'name="description" content="([^"]*)',s) or [0,''])[1];D[de].append(p)
    ca=(re.search(r'rel="canonical" href="([^"]*)',s) or [0,''])[1]
    if ca.rstrip('/')!=u.rstrip('/'): iss['canonical 불일치'].append((p,ca))
    if 'noindex' in (re.search(r'name="robots" content="([^"]*)',s) or [0,''])[1]: iss['noindex'].append(p)
    if x: iss['x-robots'].append((p,x))
    h=len(re.findall(r'<h1',s)); 
    if h!=1: iss[f'H1 {h}개'].append(p)
    b=ti.split(' | ')[0]
    if len(b)>45: iss['제목 45자 초과'].append((p,len(b)))
    if not 40<=len(de)<=110: iss['설명 길이'].append((p,len(de)))
    if 'naver-site-verification' not in s: iss['네이버 태그 없음'].append(p)
    if 'G-HK51X34WHJ' not in s: iss['GA 없음'].append(p)
    if n>300000: iss['HTML 300KB 초과'].append((p,n//1024))
    if t>1.5: iss['느림'].append((p,round(t,1)))
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        try: json.loads(j)
        except: iss['스키마 오류'].append(p)
    if re.search(r'<img(?![^>]*\balt=)',s): iss['alt 없음'].append(p)
    for a in re.findall(r'href="(/[^"#?]*)',s): L[a].add(p)
    og=re.search(r'og:image" content="([^"]*)',s)
    if not og: iss['og 이미지 없음'].append(p)
    elif 'og-default' in og[1]: iss['기본 og 이미지'].append(p)
for k,v in iss.items(): print(k,len(v),v[:6])
print('제목 중복',[v for v in T.values() if len(v)>1][:8]);print('설명 중복',[v for v in D.values() if len(v)>1][:8])
S={u.replace('https://jobok.co.kr','') or '/' for u in U}
oth=[a for a in L if a.rstrip('/') not in S and a!='/' and not re.search(r'\.(css|js|png|jpg|webp|svg|ico|xml|txt|woff2?|webmanifest|json|pdf)$',a)]
with ThreadPoolExecutor(12) as ex: Q=list(ex.map(lambda a:g('https://jobok.co.kr'+a),oth))
print('사이트맵에 없는 내부 링크',[(q[0][19:],q[1],q[4],len(L[q[0][19:]])) for q in Q][:30])
inl={p:len(L.get(p,())) for p in S};print('링크 5개 미만',sorted([(v,k) for k,v in inl.items() if v<5])[:20])
