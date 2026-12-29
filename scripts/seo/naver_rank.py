import subprocess,sys,time,re,glob
K=glob.glob('/root/.claude/skills/synced/*/jobok-keyword-title/scripts/serp_naver.py')[0]
for w in sys.argv[1:]:
    o=subprocess.run(['python3',K,w],capture_output=True,text=True,timeout=60).stdout.splitlines()
    m=[l.strip()[:110] for l in o if 'JOBOK' in l]; h=collections=[re.search(r'\[([^\]]+)\]',l).group(1) for l in o[:10] if re.search(r'\[([^\]]+)\]',l)]
    nb=sum('naver' in x for x in h); print(f'{w} | {m[:2] or "없음"} | 전체 {len(o)} | 상위10 중 네이버 {nb} | 웹 {[x for x in h if "naver" not in x][:4]}',flush=True); time.sleep(2)
