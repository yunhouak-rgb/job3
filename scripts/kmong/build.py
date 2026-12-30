import asyncio
from playwright.async_api import async_playwright
CSS='''@font-face{font-family:P;src:url(PretendardVariable.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:P;color:#1b2440;word-break:keep-all;letter-spacing:-.02em;-webkit-font-smoothing:antialiased}
.m{width:652px;height:488px;position:relative;overflow:hidden;background:var(--bg)}
.m h1{position:absolute;left:52px;top:56px;font-size:62px;line-height:1.14;font-weight:800;letter-spacing:-.045em}
.m .s{position:absolute;left:54px;font-size:23px;line-height:1.45;font-weight:600;color:#4a5575}
.pp{position:absolute;background:#fff;border-radius:6px;box-shadow:0 18px 40px rgba(35,50,100,.16)}
.ln{height:9px;border-radius:5px;background:#dfe4ef;margin:0 0 14px}
.d{width:1300px;padding:84px 80px 88px;background:#f3f5fa}
.d h2{font-size:56px;line-height:1.28;font-weight:800;letter-spacing:-.04em;margin:0 0 18px}
.d .l{font-size:31px;line-height:1.6;color:#4a5575;margin:0 0 48px}
.row{display:flex;gap:34px}.box{background:#fff;border-radius:18px;padding:44px 46px;flex:1}
.box small{display:block;font-size:27px;font-weight:700;color:#7a849f;margin-bottom:14px}.box p{font-size:34px;line-height:1.72}
.b{color:#2f54d8}.box mark{background:#dfe7ff;color:inherit;padding:0 4px}
.note{font-size:26px;line-height:1.6;color:#6a7490;margin-top:34px}
.li{border-top:3px solid #1b2440}.li>div{display:flex;gap:36px;padding:32px 4px;border-bottom:2px solid #d8deeb;font-size:33px;line-height:1.6}.li b{flex:0 0 280px;font-weight:700}.li span{color:#3d4866}
.sheet{background:#fff;border-radius:14px;padding:52px 54px;box-shadow:0 14px 40px rgba(35,50,100,.08)}
.sheet h3{font-size:32px;font-weight:700;margin-bottom:26px}.sheet .o{font-size:33px;line-height:1.9}
u.x{text-decoration:none;border-bottom:5px solid #e2694f}sup{font-size:22px;font-weight:800;color:#d5482b;margin-left:4px}
.c{margin-top:34px;border-top:2px solid #e2e7f1;padding-top:28px;font-size:30px;line-height:1.7;color:#3d4866}.c div{display:flex;gap:18px;margin-bottom:12px}.c i{font-style:normal;font-weight:800;color:#d5482b;flex:0 0 26px}
.new{margin-top:26px;background:#eaf0fe;border-radius:12px;padding:30px 34px;font-size:32px;line-height:1.8}.new b{color:#2445b4;display:block;font-size:27px;margin-bottom:6px}
'''
def main(bg,h,s,top,art): return f'<div class="m" style="--bg:{bg}"><h1>{h}</h1><div class="s" style="top:{top}px">{s}</div>{art}</div>'
ln=lambda *w:''.join(f'<div class="ln" style="width:{x}%"></div>' for x in w)
M={
'm1':main('#dfe7fb','자소서<br>첨삭','고칠 점, 이유,<br>고친 예시 문장까지',224,
 f'''<div class="pp" style="left:330px;top:70px;width:270px;height:348px;padding:32px 28px;transform:rotate(3deg)">{ln(46)}<div style="height:8px"></div>{ln(100,92)}
 <div style="position:relative;font-size:19px;font-weight:600;color:#8a93ab;margin:4px 0 6px;width:max-content">소통으로 갈등을 해결<div style="position:absolute;left:-4px;right:-4px;top:11px;height:4px;background:#e2694f;border-radius:3px;transform:rotate(-1.5deg)"></div></div>
 <div style="font-size:20px;font-weight:700;color:#2f54d8;line-height:1.45;margin-bottom:18px">할 일을 표로 나눠<br>담당자를 정했습니다</div>{ln(100,96,70)}</div>'''),
'm2':main('#dcecea','경력기술서<br>첨삭','한 일의 목록을<br>성과로 읽히게',224,
 f'''<div class="pp" style="left:352px;top:74px;width:248px;height:340px;padding:30px 26px"><div style="font-size:17px;font-weight:700;color:#8a93ab;margin-bottom:12px">영업관리 3년</div>{ln(100,84)}
 <div style="margin:18px 0;padding:14px 14px;background:#e6f3f0;border-radius:8px;font-size:18px;line-height:1.5;font-weight:700;color:#176b5f">무엇이 문제였고<br>무엇을 바꿨고<br>얼마나 달라졌나</div>{ln(100,92,60)}</div>'''),
'm3':main('#e6e3f6','비대면<br>모의면접','1:1 화상 50분,<br>끝나면 정리본까지',224,
 '''<div style="position:absolute;left:312px;top:92px;width:288px;height:300px;border-radius:18px;background:#2b2f4e;box-shadow:0 18px 40px rgba(35,50,100,.22);overflow:hidden">
 <div style="position:absolute;left:18px;top:18px;right:18px;height:168px;border-radius:12px;background:#454b78"><div style="position:absolute;left:97px;top:32px;width:58px;height:58px;border-radius:50%;background:#c9cdf0"></div><div style="position:absolute;left:69px;top:100px;width:114px;height:68px;border-radius:58px 58px 0 0;background:#c9cdf0"></div></div>
 <div style="position:absolute;left:18px;right:18px;top:202px;background:#fff;border-radius:12px;padding:13px 16px;font-size:18px;line-height:1.45;font-weight:700;color:#1b2440">그 방법을 고른<br>이유가 무엇인가요?</div></div>'''),
'm4':main('#f3e7d8','이직<br>상담 30분','옮길지, 언제 말할지,<br>연봉은 얼마를 부를지',224,
 '''<div class="pp" style="left:342px;top:82px;width:258px;height:324px;padding:30px 28px;font-size:20px;font-weight:700;line-height:1.4">'''+''.join(f'<div style="display:flex;gap:14px;align-items:center;margin-bottom:26px"><span style="flex:0 0 28px;height:28px;border-radius:8px;border:3px solid #b9743a;background:{"#b9743a" if k<2 else "#fff"}"></span>{t}</div>' for k,t in enumerate(['옮기려는 이유','남을 때 잃는 것','희망 연봉 근거','퇴사 통보 시점','합격 뒤 할 일']))+'</div>'),
'm5':main('#f6ead2','2027<br>취업운','서류·면접·합격운을<br>달마다 정리한 PDF',224,
 '<div class="pp" style="left:332px;top:88px;width:268px;height:312px;padding:28px 24px"><div style="font-size:18px;font-weight:700;color:#8a7a55;margin-bottom:18px">13개월 합격운 흐름</div><div style="display:flex;align-items:flex-end;gap:6px;height:196px">'+''.join(f'<div style="flex:1;border-radius:4px 4px 0 0;height:{v*20}%;background:{"#c8892b" if v==5 else "#ead9b4"}"></div>' for v in [2,3,3,2,2,4,5,3,3,4,4,2,2])+'</div><div style="display:flex;justify-content:space-between;font-size:15px;color:#8a7a55;margin-top:10px;font-weight:600"><span>12월</span><span>다음 12월</span></div></div>'),
}
def ba(h,l,a,b,why): return f'<div class="d"><h2>{h}</h2><p class="l">{l}</p><div class="row"><div class="box"><small>고치기 전</small><p>{a}</p></div><div class="box"><small class="b">고친 뒤</small><p>{b}</p></div></div><p class="note">{why}<br>설명을 위해 만든 예시입니다.</p></div>'
def sheet(h,l,t,o,cs,new): return f'<div class="d"><h2>{h}</h2><p class="l">{l}</p><div class="sheet"><h3>{t}</h3><div class="o">{o}</div><div class="c">'+''.join(f'<div><i>{k+1}</i><span>{c}</span></div>' for k,c in enumerate(cs))+f'</div><div class="new"><b>고친 예시 문장</b>{new}</div></div><p class="note">설명을 위해 만든 예시입니다. 실제 첨삭본은 보내 주신 글의 문장마다 표시합니다.</p></div>'
def lst(h,l,rs): return f'<div class="d"><h2>{h}</h2><p class="l">{l}</p><div class="li">'+''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in rs)+'</div></div>'
NO=('하지 않는 것','대신 써 주기, 없는 경험이나 숫자 넣기, 합격 보장')
D={
'd1a':ba('문장이 아니라<br>내용이 바뀝니다','누구나 쓰는 말을 빼고, 내가 한 일을 남깁니다.','동아리 회장으로서 소통을 통해 갈등을 해결하고 행사를 성공적으로 마쳤습니다.','행사 2주 전 <mark>역할이 겹쳐 준비가 멈췄습니다.</mark> 할 일을 표로 나눠 <mark>담당자를 한 명씩 정했고,</mark> 예정한 날에 행사를 열었습니다.','‘소통’과 ‘성공적으로’는 읽고 나면 남지 않습니다. 무엇이 문제였고 내가 무엇을 했는지로 바꿉니다.'),
'd1b':sheet('첨삭본은<br>이렇게 받습니다','걸리는 곳을 표시하고, 왜 걸리는지와 고친 문장을 같이 드립니다.','지원동기 (문항 예시)','<u class="x">평소 귀사의 제품을 애용해 온 고객으로서</u><sup>1</sup> 식품 산업의 미래를 이끌 인재가 되고자 지원했습니다. <u class="x">다양한 경험을 통해 역량을 쌓았습니다.</u><sup>2</sup>',['회사 이름만 바꾸면 어디에나 낼 수 있는 문장입니다. 이 회사여야 하는 이유가 필요합니다.','어떤 경험인지 없어서 믿을 근거가 없습니다. 직무와 닿는 경험 하나만 고르세요.'],'편의점에서 1년 일하며 매대 위치에 따라 같은 과자의 판매가 달라지는 것을 봤습니다. 이 일을 직업으로 하고 싶어 영업관리에 지원했습니다.'),
'd1c':lst('진행 순서','주문 뒤에는 크몽 메시지로만 진행합니다.',[('자료 전달','자소서, 채용공고, 마감일을 보냅니다'),('첨삭','자료를 받은 뒤 영업일 3일 안에 드립니다'),('수정','고친 글을 다시 보내면 상품에 적힌 횟수만큼 봅니다'),NO]),
'd2a':ba('업무 목록이<br>성과로 바뀝니다','같은 일도 순서와 근거에 따라 다르게 읽힙니다.','거래처 관리 및 매출 관리 업무 담당.<br>발주 및 재고 관리.','<mark>거래처 40곳의 발주를 맡아</mark> 품절이 잦은 품목을 따로 관리했습니다. <mark>주 1회 재고 점검표를 만들어</mark> 급한 추가 발주를 줄였습니다.','담당했다는 말만으로는 규모와 역할을 알 수 없습니다. 숫자는 보내 주신 자료에 있는 것만 씁니다.'),
'd2b':sheet('첨삭본은<br>이렇게 받습니다','경력마다 남길 것, 줄일 것, 앞으로 올릴 것을 나눕니다.','경력 2 (예시)','<u class="x">영업지원, 자료 작성, 회의 준비, 기타 업무</u><sup>1</sup><br><u class="x">업무 효율화에 기여</u><sup>2</sup>',['한 일을 전부 적어 핵심이 묻혔습니다. 지원 직무와 닿는 두 가지만 남기세요.','무엇을 바꿨는지 없습니다. 바꾸기 전과 뒤를 나란히 쓰세요.'],'영업팀 6명이 따로 쓰던 견적 양식을 하나로 합쳤습니다. 견적서를 다시 고치는 일이 줄어 당일 회신이 가능해졌습니다.'),
'd2c':lst('진행 순서','주문 뒤에는 크몽 메시지로만 진행합니다.',[('자료 전달','이력서·경력기술서, 지원 공고를 보냅니다'),('첨삭','자료를 받은 뒤 영업일 3일 안에 드립니다'),('범위','경력 5건까지, 순서와 분량까지 같이 봅니다'),NO]),
'd3a':lst('50분을<br>이렇게 씁니다','실제 면접처럼 묻고, 끝나면 바로 고칠 점을 말합니다.',[('실전 30분','보내 주신 자소서와 공고로 질문을 만듭니다'),('피드백 20분','답변 내용, 길이, 순서에서 걸린 곳을 짚습니다'),('정리본','질문과 고칠 점을 글로 정리해 드립니다'),('준비물','카메라와 마이크가 되는 노트북이나 휴대폰')]),
'd3b':ba('답변은<br>이렇게 고칩니다','결론을 먼저, 근거는 하나만 말합니다.','저는 책임감이 강한 사람입니다. 어떤 일이든 끝까지 하는 성격이라 주변에서도 믿고 맡겨 주셨습니다.','<mark>맡은 일을 중간에 넘기지 않습니다.</mark> 졸업 전시 일주일 전에 팀원 한 명이 빠졌을 때, <mark>그 몫을 셋으로 나눠 일정을 다시 짰고</mark> 제 날짜에 열었습니다.','성격을 설명하면 확인할 방법이 없습니다. 장면 하나를 말하면 다음 질문도 준비하기 쉽습니다.'),
'd3c':lst('진행 순서','주문 뒤에는 크몽 메시지로만 진행합니다.',[('시간 정하기','가능한 시간을 두세 개 보내면 맞춥니다'),('자료 전달','하루 전까지 자소서와 공고를 보냅니다'),('화상 진행','정한 시간에 보내 드린 링크로 들어옵니다'),('하지 않는 것','실제 기출 유출, 외워서 읽을 답안 만들기, 합격 보장')]),
'd5c':lst('주문하면<br>이렇게 받습니다','크몽 메시지로 생년월일만 보내면 됩니다.',[('보낼 것','이름이나 별명, 생년월일, 양력·음력'),('받는 것','A4 PDF 한 부. 2026년 12월부터 2027년 12월까지'),('걸리는 시간','정보를 받은 뒤 2일 안'),('알아 둘 것','재미로 보는 콘텐츠입니다. 합격을 예측하거나 보장하지 않습니다')]),
'd4a':lst('30분 동안<br>정리합니다','막연한 고민을 할 일 순서로 바꿉니다.',[('옮길지 말지','지금 자리에서 풀 수 있는 문제인지부터 봅니다'),('언제 말할지','합격 통보, 퇴사 통보, 입사일 순서를 짭니다'),('얼마를 부를지','현재 연봉과 근거로 희망 금액을 정리합니다'),('요약 메모','상담이 끝나면 정한 내용을 글로 드립니다')]),
'd4b':lst('진행 순서','주문 뒤에는 크몽 메시지로만 진행합니다.',[('상황 전달','경력, 고민, 걸리는 점을 짧게 적습니다'),('시간 정하기','가능한 시간을 두세 개 보내면 맞춥니다'),('화상 30분','보내 드린 링크로 들어와 1:1로 진행합니다'),('하지 않는 것','법률·노무 상담, 회사 소개나 알선, 합격 보장')]),
}
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1400,'height':1200})
        for k,v in {**M,**D}.items():
            open('t.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{v}')
            await pg.goto('file:///home/claude/work/kmong/t.html');await pg.evaluate('document.fonts.ready')
            await pg.locator('.m,.d').first.screenshot(path=f'{k}.png')
        await b.close()
asyncio.run(go())
