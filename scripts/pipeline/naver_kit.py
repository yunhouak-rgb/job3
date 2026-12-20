"""네이버 블로그(당글) 발행용 원고 패키지 생성.
사용: python3 naver_kit.py <작업폴더> <이미지이름> "<제목>" "<태그,콤마>" <출력.html>
작업폴더/body.txt: 본문. '■ ' 소제목, '[이미지N] 캡션: ...' 이미지 위치. 작업폴더/<이미지이름>-N.jpg 필요."""
import sys,base64,re,html
d,name,T,tags,out=sys.argv[1:6]
body=open(f'{d}/body.txt',encoding='utf-8').read(); parts=[]
for line in body.split('\n'):
    m=re.match(r'\[이미지(\d)\] 캡션:(.*)',line)
    if m:
        i=m.group(1); b=base64.b64encode(open(f'{d}/{name}-{i}.jpg','rb').read()).decode()
        parts.append(f'<figure><img src="data:image/jpeg;base64,{b}" style="width:100%;max-width:540px"><figcaption>{html.escape(m.group(2).strip())}</figcaption><div class="note">파일명: {name}-{i}.jpg</div></figure>')
    elif line.startswith('■ '): parts.append(f'<h3>{html.escape(line[2:])}</h3>')
    elif line.strip(): parts.append(f'<p>{html.escape(line)}</p>')
open(out,'w',encoding='utf-8').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{T}</title><style>body{{font-family:sans-serif;max-width:720px;margin:24px auto;line-height:1.8;padding:0 16px}}h3{{margin-top:28px}}figcaption{{font-size:.9rem;color:#666}}.note{{font-size:.8rem;color:#999}}.box{{background:#f6f3ea;padding:12px 16px;border-radius:8px}}</style></head><body><div class="box"><b>발행 정보</b><br>블로그: 당글 (blog.naver.com/dang-guel)<br>제목: {T}<br>태그: {tags}<br>소제목은 '소제목' 서식, 이미지는 [이미지] 위치에 1장씩.</div><h1>{T}</h1>{''.join(parts)}</body></html>''')
plain=re.sub(r'https://\S+','',re.sub(r'\[이미지\d\] 캡션:[^\n]*','',body))
print(out,'제목',len(T),'자 / 본문',len(plain),'자')
