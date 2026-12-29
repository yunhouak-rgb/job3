import sys,re,time,urllib.parse,urllib.request,html
B=__import__('os').getcwd()+'/'
for p in sys.argv[1:]:
    t=re.search(r'<title>([^<|]*)',open(B+p+'.html',encoding='utf-8').read()).group(1)
    n=html.unescape(re.sub(r'\(.*','',t)).strip()
    u='https://search.naver.com/search.naver?where=web&query='+urllib.parse.quote('site:jobok.co.kr '+n)
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36','Accept-Language':'ko-KR'}),timeout=15).read().decode('utf-8','ignore')
    except Exception as e: print(p,'ERR',e);break
    ok=re.search(r'jobok\.co\.kr/'+re.escape(p)+r'(?![\w-])',s)
    print(('있음 ' if ok else '없음 ')+p,'|',n,flush=True);time.sleep(2.5)
