"""네이버 IndexNow 직접 제출. 사용: python3 scripts/seo/naver_indexnow.py https://jobok.co.kr/tools/dday ... (인수 없으면 사이트맵 전체)"""
import re,sys,json,urllib.request
K='e5d95808098e750e8e4d4ad7f05f7414'
u=sys.argv[1:] or re.findall(r'<loc>([^<]+)',open('sitemap.xml').read())
for h in ('https://searchadvisor.naver.com/indexnow','https://api.indexnow.org/indexnow'):
    r=urllib.request.Request(h,data=json.dumps({"host":"jobok.co.kr","key":K,"keyLocation":f"https://jobok.co.kr/{K}.txt","urlList":u}).encode(),headers={'Content-Type':'application/json; charset=utf-8'})
    print(h,len(u),urllib.request.urlopen(r,timeout=30).status)
