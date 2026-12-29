"""네이버 AI 브리핑: 요약 앞부분, 출처, jobok 인용 여부, 통합검색 노출 여부"""
import sys,re,time,json,urllib.parse,urllib.request
def get(q):
    u='https://search.naver.com/search.naver?where=nexearch&query='+urllib.parse.quote(q)
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36','Accept-Language':'ko-KR'}),timeout=20).read().decode('utf-8','ignore')
def aib(s):
    i=s.find('"templateId":"aibAnswer"')
    if i<0: return None
    k=s.rfind('{"id"',0,i); 
    a=s.find('"props":',i)+8
    try: return json.JSONDecoder().raw_decode(s[a:])[0]
    except Exception as e: return {'err':str(e),'raw':s[a:a+200]}
def walk(o,f):
    if isinstance(o,dict):
        f(o);[walk(v,f) for v in o.values()]
    elif isinstance(o,list): [walk(v,f) for v in o]
if __name__=='__main__':
    full='-v' in sys.argv
    for q in [x for x in sys.argv[1:] if x!='-v']:
        s=get(q);p=aib(s);sj=sorted(set(re.findall(r'jobok\.co\.kr/(?:blog|tools)?/?[\w-]+',s))-{'jobok.co.kr/favicon'})
        if not p: print(f'[{q}] AI 없음 | 통합검색 jobok {sj}');time.sleep(2.5);continue
        md=re.sub(r'<template.*?</template>|<[^>]+>','',p.get('summary',{}).get('markdown','')) if 'summary' in p else str(p)[:200]
        S=[]
        def f(d):
            u=d.get('url') or d.get('link')
            if isinstance(u,str) and u.startswith('http') and d.get('title') and u not in [x[0] for x in S]: S.append((u,d.get('platform') or d.get('name') or '',d['title']))
        walk(p.get('citationRenderData',p),f)
        cj=[x for x in S if 'jobok' in x[0]]
        host=[re.sub(r'^(www|m)\.','',urllib.parse.urlparse(u).netloc) for u,_,_ in S]
        print(f'[{q}] AI 있음 | 출처 {len(S)} {host[:10]} | jobok 인용 {bool(cj)} | 통합검색 jobok {sj}')
        if full: print('   요약:',re.sub(r'\s+',' ',md)[:500]);[print('   -',u[:80],'|',t[:60]) for u,_,t in S[:8]]
        sys.stdout.flush();time.sleep(2.5)
