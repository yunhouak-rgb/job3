exec(open('/home/claude/work/tools4/up.py').read().split('# ================= 디데이')[0])
CSSB=re.search(r"CSSB='''(.*?)'''",open('/home/claude/work/tools4/up3.py').read(),re.S).group(1)
s=load('word-count')
F=[('세특 500자는 몇 바이트인가요?','한글로만 쓰면 1,500바이트입니다. 한글 1자가 3바이트이기 때문입니다. 띄어쓰기와 숫자, 영문은 1바이트라서 실제로는 500자보다 조금 더 들어갑니다.'),
('나이스에서 엔터는 몇 바이트인가요?','2026학년도 기재요령을 인용한 계산기들은 1바이트로 세고, 2바이트로 세는 계산기도 있습니다. 이 계산기는 1바이트가 기본이며 2바이트로 바꿀 수 있습니다. 한도에 가까우면 나이스 입력 화면에서 확인하세요.'),
('일반 글자수 세기와 결과가 왜 다른가요?','취업 사이트 등은 한글을 2바이트로 세는 곳이 많고, 나이스는 3바이트로 셉니다. 같은 500자라도 1,000바이트와 1,500바이트로 다르게 나옵니다.'),
('입력한 내용이 저장되거나 전송되나요?','전송되지 않습니다. 브라우저 안에서만 계산하고, 창을 닫으면 사라집니다. 학생 이름 같은 개인정보는 지우고 붙여 넣는 편이 안전합니다.')]
s=meta(s,'나이스 바이트 계산기 (2026 생기부 글자수·세특 1,500바이트)','나이스 기준으로 생기부 글자수와 바이트를 셉니다. 한글 3바이트, 영문·숫자·띄어쓰기 1바이트로 계산하고 세특·창체·행특 한도까지 남은 글자를 알려 줍니다.','나이스 바이트 계산기','생기부에 쓸 글을 붙여 넣으면 바이트와 남은 분량이 바로 나옵니다. 내용은 서버로 보내지 않습니다.','나이스 바이트 계산기',F)
s=s.replace('https://jobok.co.kr/tools/word-count','https://jobok.co.kr/tools/neis-byte-counter')
s=re.sub(r'(<div class="tool-hero__label">)[^<]*',r'\1글자수 도구',s,count=1)
lim=[('세부능력 및 특기사항 (과목별)',500),('자율·자치활동 특기사항',500),('동아리활동 특기사항',500),('진로활동 특기사항',500),('행동특성 및 종합의견',300)]
opt=''.join(f'<option value="{n*3}">{k} {n*3:,}바이트</option>' for k,n in lim)
new=f'''<div class="t4"><div class="g2"><label>항목 (2026학년도 고등학교)<select id="nK" class="tool-input" style="margin:6px 0 0;height:50px">{opt}<option value="0">직접 입력</option></select></label><label>한도 (바이트)<input type="number" id="nL" inputmode="numeric" value="1500"></label></div>
<textarea id="nT" style="margin-top:14px" placeholder="생기부에 쓸 글을 붙여 넣으세요" aria-label="바이트를 셀 글"></textarea>
<p style="margin:14px 0 0;color:#4b5571">바이트</p><p class="big" style="margin:0"><span id="nB">0</span></p><div id="nR" aria-live="polite" style="margin:8px 0 10px"></div>
<div class="rw"><span>글자수 (공백 포함)</span><b id="nC">0자</b></div><div class="rw"><span>글자수 (공백 제외)</span><b id="nN">0자</b></div><div class="rw"><span>줄바꿈</span><b id="nE">0번</b></div>
<label class="ck"><input type="checkbox" id="n2"> 엔터를 2바이트로 세기</label><br><button class="lb" type="button" id="nCp">전체 복사</button><button class="lb x" type="button" id="nX">지우기</button></div>
<div class="tool-seo"><section class="ab" id="ab"><h2>나이스는 바이트를 어떻게 세나요?</h2><p><strong>나이스는 한글 1자를 3바이트, 영문·숫자·띄어쓰기를 1바이트로 셉니다.</strong> 글자 수가 아니라 바이트로 제한하기 때문에 일반 글자수 세기와 결과가 다릅니다.</p><table><thead><tr><th>글자</th><th>바이트</th><th>1,500바이트에 들어가는 양</th></tr></thead><tbody><tr><td>한글</td><td>3바이트</td><td>500자</td></tr><tr><td>영문·숫자</td><td>1바이트</td><td>1,500자</td></tr><tr><td>띄어쓰기·마침표</td><td>1바이트</td><td></td></tr><tr><td>엔터</td><td>1바이트 (2바이트로 세는 계산기도 있음)</td><td></td></tr></tbody></table></section>
<section class="ab"><h2>생기부 항목별 글자수는 얼마인가요?</h2><p><strong>2026학년도 고등학교는 세특과 창의적 체험활동이 항목마다 500자(1,500바이트), 행동특성 및 종합의견이 300자(900바이트)입니다.</strong> 진로활동은 700자에서 500자로, 행동특성 및 종합의견은 500자에서 300자로 줄었습니다.</p><table><thead><tr><th>항목</th><th>글자수</th><th>바이트</th></tr></thead><tbody>{''.join(f'<tr><td style="white-space:normal">{k}</td><td>{n}자</td><td>{n*3:,}</td></tr>' for k,n in lim)}</tbody></table><p class="nt">1·2학년 공통과목(공통국어 등)은 1과 2를 더해 500자입니다. 초등학교와 중학교는 한도가 다르니 "직접 입력"으로 바꿔 쓰세요. 학년도마다 바뀔 수 있어 최종 확인은 나이스 화면과 <a href="https://star.moe.go.kr/web/contents/m21100.do?schYr=2026" target="_blank" rel="noopener">교육부 학교생활기록부 종합지원포털</a>에서 하세요.</p></section>
<h2>바이트가 넘칠 때 줄이는 방법</h2><ol><li>"~하는 모습을 보임"을 "~함"으로 줄입니다. 한글 6자를 빼면 18바이트가 줄어듭니다.</li><li>같은 뜻이 겹치는 꾸밈말을 지웁니다.</li><li>활동 이름을 한 번만 쓰고 다음부터는 생략합니다.</li><li>그래도 넘치면 근거가 약한 문장부터 뺍니다.</li></ol>
{faqh(F)}
<h2>이어서 쓰는 도구</h2>{LK([('/tools/word-count','글자수 세기 (공백 포함·제외)'),('/tools/cover-letter-form','자기소개서 양식'),('/tools/pdf-merge','PDF 합치기')])}</div>'''
s=body(s,new)
s=re.sub(r"<script>\n\(function\(\)\{\nvar \$=function\(i\)\{return document\.getElementById\(i\);\},t=\$\('wcInput'\).*?</script>\n",'',s,flags=re.S);assert 'wcInput' not in s,s[s.find('wcInput')-200:s.find('wcInput')+100]
s=s.replace('</head>',CSSB+'\n</head>',1)
JS=r'''<script>
(function(){
var $=function(i){return document.getElementById(i);},t=$('nT'),sent=0;
function by(s,e){var n=0;for(var c of s){var p=c.codePointAt(0);n+=c==='\n'?e:p<128?1:p<2048?2:p<65536?3:4;}return n;}
function go(){var v=t.value.replace(/\r/g,''),a=Array.from(v),e=$('n2').checked?2:1,b=by(v,e),L=parseInt($('nL').value,10)||0;
$('nB').textContent=b.toLocaleString();$('nC').textContent=a.length.toLocaleString()+'자';$('nN').textContent=a.filter(function(x){return !/\s/.test(x);}).length.toLocaleString()+'자';$('nE').textContent=(v.split('\n').length-1)+'번';
if(L){var o=b>L,p=Math.round(b/L*100),d=Math.abs(L-b);$('nR').innerHTML='<div style="height:8px;border-radius:9px;background:rgba(19,27,54,.1);overflow:hidden"><div style="height:100%;border-radius:9px;width:'+Math.min(100,p)+'%;background:'+(o?'#b3263a':'#2f54d8')+'"></div></div><p style="margin:8px 0 0;font-weight:600;color:'+(o?'#b3263a':'inherit')+'">'+d.toLocaleString()+'바이트 '+(o?'넘었습니다':'남았습니다')+' (한글 약 '+(o?Math.ceil(d/3):Math.floor(d/3)).toLocaleString()+'자)</p>';}else $('nR').innerHTML='';
if(a.length>20&&!sent){sent=1;try{gtag('event','tool_calc',{tool:'neis'});}catch(e){}}}
t.oninput=$('nL').oninput=$('n2').onchange=go;$('nK').onchange=function(){if(+this.value)$('nL').value=this.value;else{$('nL').focus();$('nL').select();}go();};$('nL').addEventListener('input',function(){$('nK').value=['1500','900'].indexOf(this.value)<0?'0':$('nK').value;});
$('nCp').onclick=function(){var b=this;(navigator.clipboard?navigator.clipboard.writeText(t.value):Promise.reject()).then(function(){b.textContent='복사했습니다';},function(){t.select();b.textContent='선택했습니다. 복사하세요';});setTimeout(function(){b.textContent='전체 복사';},1800);};
$('nX').onclick=function(){t.value='';go();t.focus();};go();
})();
</script>'''
i=s.rfind('</body>');s=s[:i]+JS+'\n'+s[i:];save('neis-byte-counter',s)
