#!/usr/bin/env python3
"""퍼가기용 계산기(embed/*.html)를 도구 페이지에서 잘라 만든다. 도구를 고치면 저장소 루트에서 다시 실행한다.
광고·GA·메뉴·본문은 빼고 계산기와 스크립트만 남긴다. 검색에는 노출하지 않는다(noindex)."""
import re,os
TOOLS=[ # slug, 이름, 시작 표식, 끝 표식, iframe 높이
('dday','디데이 계산기','<div class="t4"><div class="tt"','<div class="tool-seo">',760),
('word-count','글자수 세기','<div class="t4"><textarea','<div class="tool-seo">',920),
('neis-byte-counter','나이스 바이트 계산기','<div class="t4"><div class="g2">','<div class="tool-seo">',910),
('career-length','경력 계산기','<div class="t4"><div id="cr">','<div class="tool-seo">',720),
('annual-leave','연차 계산기','<div class="t4"><div class="tt"','<div class="tool-seo">',980),
('salary','연봉 실수령액 계산기','<div class="tool-box">','<div class="salary-seo-content"',1060),
('unemployment-benefit','실업급여 계산기','<div class="ui-quick">','<div class="cluster-box"',1500),
('weekly-holiday-pay','주휴수당 계산기','<div class="tool-box">','<div style="margin:40px 0 72px;"><div class="cluster-box"',870),
]
CSS='''html,body{background:#fff;margin:0}body{padding:4px;font-family:"Pretendard Variable",Pretendard,sans-serif;color:#131b36}
body .t4,body .tool-box{margin:0!important;border:1px solid #dfe5f0;border-radius:18px;padding:20px 18px}
body .tab-bar,body .ui-quick{margin-top:0!important}
.nx,.sev-next,#wcNext{display:none!important}
.emf{margin:12px 4px 6px;font-size:.9rem;line-height:1.6;color:#4b5571}.emf a{color:#2445b4;text-decoration:underline;text-underline-offset:3px}'''
def build():
    os.makedirs('embed',exist_ok=True)
    for slug,name,a,z,_ in TOOLS:
        h=open(f'tools/{slug}.html',encoding='utf-8').read();m=h[h.index('<main'):h.index('</main>')]
        m=m[m.index('tool-hero__title'):];i=m.index(a);j=m.index(z,i);calc=re.sub(r'<p class="emb-l".*?</p>','',m[i:j],flags=re.S).strip().replace('href="javascript:','target="_self" href="javascript:')
        head=h[:h.index('</head>')];st=''.join(re.findall(r'<style.*?</style>',head,re.S))
        site=re.search(r'<link rel="stylesheet" href="/assets/site[^>]+>',head).group(0);pre=re.search(r'<link rel="stylesheet" href="[^"]*pretendard[^>]+>',head).group(0)
        js=''.join('<script>'+x+'</script>\n' for x in re.findall(r'<script>(.*?)</script>',h[h.index('</main>'):],re.S))
        out=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{name}</title><meta name="robots" content="noindex" /><base target="_blank" />
<script>window.gtag=function(){{}};</script>
{pre}{site}{st}<style>{CSS}</style></head><body>
{calc}
<p class="emf"><a href="/tools/{slug}?utm_source=embed&amp;utm_medium=widget&amp;utm_campaign={slug}" rel="nofollow noopener">계산 기준과 예시 보기</a> 좋은 취업</p>
{js}</body></html>
'''
        open(f'embed/{slug}.html','w',encoding='utf-8').write(out);print('embed',slug,len(out))
if __name__=='__main__':build()
