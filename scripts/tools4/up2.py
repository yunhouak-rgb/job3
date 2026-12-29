exec(open('/home/claude/work/tools4/up.py').read().split('# ================= 디데이')[0])
COM=r'''var $=function(i){return document.getElementById(i);},DAY=864e5,W='일월화수목금토';
function P(v){if(!v)return null;var a=v.split('-');return Date.UTC(+a[0],a[1]-1,+a[2]);}
function I(t){return new Date(t).toISOString().slice(0,10);}
function T(){var n=new Date();return Date.UTC(n.getFullYear(),n.getMonth(),n.getDate());}
function K(t){var d=new Date(t);return d.getUTCFullYear()+'.'+(d.getUTCMonth()+1)+'.'+d.getUTCDate()+'.';}
function AM(a,n){var x=new Date(a),q=new Date(Date.UTC(x.getUTCFullYear(),x.getUTCMonth()+n,1)),l=new Date(Date.UTC(q.getUTCFullYear(),q.getUTCMonth()+1,0)).getUTCDate();return Date.UTC(q.getUTCFullYear(),q.getUTCMonth(),Math.min(x.getUTCDate(),l));}
function row(k,v){return '<div class="rw"><span>'+k+'</span><b>'+v+'</b></div>';}
'''
TB=r'''var tb=[].slice.call(document.querySelectorAll('.tt button')),tp=[].slice.call(document.querySelectorAll('.tp'));'''
def addjs(s,js): i=s.rfind('</body>');return s[:i]+'<script>\n(function(){\n'+js+'\n})();\n</script>\n'+s[i:]

# ========== 연차 ==========
s=load('annual-leave');A=aside(s)
F=[('입사 1년 미만이면 연차가 며칠인가요?','1개월을 개근할 때마다 1일씩, 최대 11일입니다. 이 연차는 입사일로부터 1년이 되기 전까지 써야 합니다.'),
('딱 1년만 일하고 퇴사하면 15일이 생기나요?','생기지 않습니다. 15일은 1년을 마친 다음 날에도 재직 중이어야 발생한다는 것이 대법원 2021년 판결과 고용노동부 해석입니다. 하루 차이로 최대 11일과 26일로 갈립니다.'),
('회계연도 기준이면 첫해 연차는 어떻게 계산하나요?','15일 × 입사한 해의 재직일수 ÷ 365로 계산해 다음 해 1월 1일에 줍니다. 7월 1일 입사라면 184일이므로 약 7.56일입니다. 여기에 1년 미만 월 단위 연차가 따로 붙습니다.'),
('3년차 연차는 며칠인가요?','만 3년이 되는 날 16일이 생깁니다. 이후 2년마다 1일씩 늘어 만 5년에 17일, 만 7년에 18일이고 한도는 25일입니다.'),
('아르바이트도 연차가 있나요?','상시근로자 5인 이상 사업장에서 1주 소정근로시간이 평균 15시간 이상이면 있습니다. 주 40시간보다 짧게 일하면 근로시간에 비례한 시간 단위로 계산하므로 이 계산기의 일수와 다를 수 있습니다.')]
s=meta(s,'연차 계산기 (입사일·회계연도 기준, 남은 연차 개수)','입사일을 넣으면 오늘 기준 연차 개수가 나옵니다. 입사일 기준과 회계연도 기준을 모두 계산하고, 쓴 연차를 넣으면 남은 연차와 다음 발생일을 알려 줍니다.','연차 계산기','입사일을 넣으면 지금 쓸 수 있는 연차가 나옵니다. 입사일 기준과 회계연도 기준을 모두 계산합니다.','연차 계산기',F)
yrs=''.join(f'<tr><td>만 {a}년{f"~{b}년" if b!=a else ""}</td><td>{v}일</td></tr>' for a,b,v in [(1,2,15),(3,4,16),(5,6,17),(7,8,18),(9,10,19),(11,12,20),(13,14,21),(15,16,22),(17,18,23),(19,20,24)])+'<tr><td>만 21년 이상</td><td>25일</td></tr>'
new=f'''<div class="t4"><div class="tt" role="tablist"><button type="button" role="tab" aria-selected="true">입사일 기준</button><button type="button" role="tab" aria-selected="false">회계연도 기준</button></div>
<div class="g2"><label>입사일<input type="date" id="jD"></label><label>기준일<input type="date" id="bD"></label><label>이미 쓴 연차 (일)<input type="number" id="uD" inputmode="decimal" min="0" step="0.5" placeholder="0"></label><label>월 통상임금 (만원, 선택)<input type="number" id="wD" inputmode="numeric" min="0" placeholder="넣으면 수당도 계산"></label></div>
<div id="lR" aria-live="polite"></div><p style="margin:12px 0 0;color:#4b5571;font-size:.95rem">상시근로자 5인 이상, 주 40시간, 개근과 출근율 80% 이상을 전제로 합니다.</p></div>
<div class="tool-seo"><h2>연차는 언제 며칠 생기나요?</h2><p><strong>1년 미만은 한 달 개근마다 1일, 1년이 지나면 15일, 만 3년부터는 2년마다 1일이 더 붙습니다.</strong> 근로기준법 제60조의 최소 기준이고 한도는 25일입니다.</p>
<div class="t4" style="margin-top:0"><table><thead><tr><th>근속</th><th>연차 개수</th></tr></thead><tbody><tr><td>1년 미만</td><td>최대 11일</td></tr>{yrs}</tbody></table></div>
<h2>입사일 기준과 회계연도 기준은 무엇이 다른가요?</h2><p>법의 원칙은 입사일 기준입니다. 회사가 관리하기 쉽게 매년 1월 1일에 한꺼번에 주는 방식이 회계연도 기준입니다. 입사한 다음 해 1월 1일에는 <strong>15일 × 입사한 해의 재직일수 ÷ 365</strong>를 줍니다.</p><p>회계연도 기준을 쓰더라도 근로자에게 불리하면 안 됩니다. 퇴사할 때 입사일 기준으로 다시 계산해서 모자란 일수는 정산받습니다. 소수점 처리와 가산일을 붙이는 시점은 회사 규정마다 다르므로 취업규칙을 확인하세요.</p>
<h2>연차가 생기지 않는 경우</h2><ul><li><strong>상시근로자 5인 미만 사업장:</strong> 법정 연차 규정이 적용되지 않습니다.</li><li><strong>1주 소정근로시간 15시간 미만:</strong> 초단시간 근로자는 제외됩니다.</li></ul><p>계약직인지 정규직인지는 기준이 아닙니다.</p>
<h2>못 쓴 연차는 돈으로 받나요?</h2><p>생긴 날부터 1년 안에 쓰지 못하면 원칙적으로 <strong>1일 통상임금 × 남은 일수</strong>를 받습니다. 회사가 법에서 정한 절차대로 연차 사용을 촉진했다면 지급 의무가 없을 수 있습니다. 금액은 <a href="/tools/annual-leave-pay">연차수당 계산기</a>, 절차는 <a href="/blog/annual-leave-promotion-worker">연차촉진과 연차수당</a>에서 확인하세요.</p>
<p data-xl="b-public-holidays-2027">남은 연차를 붙여 쓸 날은 <a href="/blog/public-holidays-2027">2027 공휴일 달력</a>에 있습니다.</p>
{A}
{faqh(F)}
<h2>함께 쓰는 도구</h2>{LK([('/tools/annual-leave-pay','연차수당 계산기'),('/tools/leave-request','휴가신청서 양식'),('/tools/career-length','근속기간 계산기'),('/tools/severance','퇴직금 계산기'),('/tools/dday','디데이 계산기')])}</div>'''
s=body(s,new)
i=s.find('function calcLeave(){');j=s.find('</script>',i);s=s[:i]+s[j:]
s=addjs(s,COM+r'''
function Y(n){return n<1?0:Math.min(15+Math.floor((n-1)/2),25);}
function yrs(j,b){var y=0;while(AM(j,(y+1)*12)<=b)y++;return y;}
function mon(j,b){var m=0;while(m<11&&AM(j,m+1)<=b)m++;return m;}
/* 입사일 기준: 지금 쓸 수 있는 연차, 내역, 다음 발생 */
function byJoin(j,b){var y=yrs(j,b),h=[],m=mon(j,b);h.push(['1년 미만 월 단위',m,AM(j,12)]);for(var n=1;n<=y;n++)h.push(['만 '+n+'년 ('+K(AM(j,n*12))+')',Y(n),AM(j,(n+1)*12)]);
 return {now:y?Y(y):m,h:h,next:y?[AM(j,(y+1)*12),Y(y+1)]:m<11?[AM(j,m+1),1]:[AM(j,12),15],y:y};}
/* 회계연도 기준: 1월 1일 부여분 + 아직 1년이 안 된 월 단위 연차 */
function byYear(j,b){var jy=new Date(j).getUTCFullYear(),by=new Date(b).getUTCFullYear(),h=[],m=mon(j,b),y=yrs(j,b),cur=0;h.push(['1년 미만 월 단위',m,AM(j,12)]);
 for(var q=jy+1;q<=by;q++){var t=Date.UTC(q,0,1),k=yrs(j,t),v=k>=1?Y(k):Math.round(15*((t-j)/DAY)/365*100)/100;h.push([q+'년 1월 1일'+(k<1?' (비례)':''),v,Date.UTC(q+1,0,1)]);cur=v;}
 var t2=Date.UTC(by+1,0,1),k2=yrs(j,t2),v2=k2>=1?Y(k2):Math.round(15*((t2-j)/DAY)/365*100)/100;
 return {now:Math.round((cur+(y<1?m:0))*100)/100,h:h,next:[t2,v2],y:y};}
var mode=0,sent=0;
function go(){var j=P($('jD').value),b=P($('bD').value),o=$('lR');if(j===null||b===null){o.innerHTML='';return;}if(b<j){o.innerHTML='<p style="color:#b3263a;font-weight:600;margin:14px 0 0">기준일이 입사일보다 빠릅니다.</p>';return;}
 var r=mode?byYear(j,b):byJoin(j,b),u=Math.max(0,parseFloat($('uD').value)||0),w=parseFloat($('wD').value)||0,left=Math.round((r.now-u)*100)/100;
 var h='<p style="margin:18px 0 0;color:#4b5571">'+(u?'남은 연차':'지금 쓸 수 있는 연차')+'</p><p class="big" style="margin:0 0 6px">'+left+'일</p>';
 if(left<0)h+='<p style="color:#b3263a;margin:0 0 6px">발생한 연차보다 '+(-left)+'일 더 썼습니다. 퇴사할 때 정산 대상이 될 수 있습니다.</p>';
 if(u)h+=row('발생',r.now+'일')+row('사용',u+'일');
 h+=row('근속','만 '+r.y+'년 '+Math.floor((b-AM(j,r.y*12))/DAY)+'일')+row('다음 발생',K(r.next[0])+' '+r.next[1]+'일');
 if(w>0&&left>0)h+=row('남은 연차를 수당으로 (세전)','약 '+Math.round(w*10000/209*8*left).toLocaleString()+'원');
 h+='<details style="margin-top:8px"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center;color:var(--pt);font-weight:600">발생 내역 보기</summary>'+r.h.map(function(x){return row(x[0],x[1]+'일, '+K(x[2]-DAY)+'까지');}).join('')+'</details>';
 h+='<p style="margin:10px 0 0;color:#4b5571;font-size:.95rem">'+(mode?'1월 1일에 한꺼번에 주는 방식입니다. 소수점 처리와 가산 시점은 회사 규정에 따라 다릅니다.':'앞 기간에 쓰지 못한 연차는 기한이 지난 것으로 보고 뺐습니다.')+'</p>'+leaveNext(r.y,r.now,0,r.next[1]);o.innerHTML=h;
 if(!sent){sent=1;try{gtag('event','tool_calc',{tool:'annual-leave'});}catch(e){}}}
'''+TB+r'''tb.forEach(function(b,i){b.onclick=function(){mode=i;tb.forEach(function(x,k){x.setAttribute('aria-selected',i===k);});go();};});
$('bD').value=I(T());['jD','bD','uD','wD'].forEach(function(i){$(i).addEventListener('input',go);});window.__al={j:byJoin,y:byYear,P:P,I:I};''')
save('annual-leave',s)

# ========== 연차수당 ==========
s=load('annual-leave-pay')
A=aside(s)
F=[('연차수당은 어떻게 계산하나요?','1일 통상임금 × 못 쓴 연차 일수입니다. 1일 통상임금은 월 통상임금 ÷ 209시간 × 8시간으로 구합니다(주 40시간 근무 기준).'),
('통상임금에 상여금과 성과급도 들어가나요?','정기적·일률적으로 주기로 정한 상여금은 들어갑니다. 2024년 12월 19일 대법원 판결 이후에는 재직 중이어야 준다는 조건이 붙어 있어도 그 이유만으로 빠지지 않습니다. 실적에 따라 달라지는 순수한 성과급은 보통 빠집니다.'),
('연차를 못 쓰면 무조건 수당을 받나요?','원칙적으로 받습니다. 다만 회사가 법에서 정한 절차대로 연차 사용을 촉진했는데도 쓰지 않았다면 지급 의무가 없을 수 있습니다. 5인 미만 사업장과 주 15시간 미만 근로자는 법정 연차가 없습니다.'),
('퇴사할 때 남은 연차수당은 퇴직금에 포함되나요?','퇴사하면서 비로소 생긴 연차수당은 퇴직금과 별도로 받습니다. 퇴직 전년도에 생겨 이미 받은 연차수당은 그 3/12이 퇴직금을 계산하는 평균임금에 들어갑니다.')]
s=meta(s,'연차수당 계산기 (월급별 1일 금액표·퇴사 정산)','월 통상임금과 못 쓴 연차 일수를 넣으면 연차수당을 계산합니다. 월급 200만~500만 원의 1일·5일·15일 연차수당 표와 통상임금에 들어가는 항목을 정리했습니다.','연차수당 계산기','월 통상임금과 남은 연차를 넣으면 받을 금액이 나옵니다. 월급별 1일 금액은 아래 표에서 바로 볼 수 있습니다.','연차수당 계산기',F)
won=lambda x:f'{round(x):,}'
tr=''.join(f'<tr><td>{w}만</td><td>{won(w*10000/209*8)}</td><td>{won(w*10000/209*8*5)}</td><td>{won(w*10000/209*8*15)}</td></tr>' for w in range(200,501,50))
new=f"""<div class="t4"><div class="g2"><label>월 통상임금 (만원)<input type="number" id="mPay" inputmode="decimal" min="0" placeholder="예: 300"></label><label>못 쓴 연차 (일)<input type="number" id="unusedDays" inputmode="decimal" min="0" step="0.5" placeholder="예: 5"></label><label>1주 소정근로시간<input type="number" id="weekHrs" inputmode="numeric" min="1" max="40" value="40"></label></div><p style="margin:10px 0 0;color:#4b5571;font-size:.95rem">통상임금은 기본급에 매달 정해진 수당과 정기상여금을 더한 금액입니다.</p><div id="aR" aria-live="polite"></div></div>
<div class="tool-seo"><h2>월급별 연차수당은 얼마인가요?</h2><div class="t4" style="margin-top:0"><table><thead><tr><th>월급</th><th>1일</th><th>5일</th><th>15일</th></tr></thead><tbody>{tr}</tbody></table></div><p>단위는 원입니다. 월 통상임금 기준, 주 40시간 근무(월 209시간), 세금을 떼기 전 금액입니다.</p>
<h2>연차수당은 어떻게 계산하나요?</h2><p><strong>월 통상임금 ÷ 209시간 × 8시간 × 못 쓴 일수</strong>입니다. 월 통상임금이 300만 원이면 통상시급은 약 14,354원, 1일은 약 114,833원입니다. 209시간은 주 40시간에 주휴 8시간을 더해 한 달 평균 주수를 곱한 값입니다.</p>
<h2>통상임금에는 무엇이 들어가나요?</h2><p>월급 전체가 아니라, 일한 대가로 <strong>정기적·일률적으로 주기로 정한 임금</strong>입니다. 예전에 있던 "고정성" 조건은 2024년 12월 19일 대법원 판결로 없어졌습니다.</p><ul><li><strong>들어가는 것:</strong> 기본급, 직책수당, 자격수당, 정기상여금</li><li><strong>보통 빠지는 것:</strong> 연장근로수당, 실적에 따라 달라지는 성과급</li><li><strong>확인이 필요한 것:</strong> 식대, 최소 지급액이 정해진 성과급</li></ul><p>판결 내용은 <a href="/blog/ordinary-wage-vs-average-wage">통상임금과 평균임금 차이</a>에 정리했습니다.</p>
<h2>언제 받고, 언제 못 받나요?</h2><p>연차는 생긴 날부터 1년 안에 쓰고, 못 쓰면 수당으로 받는 것이 원칙입니다. 회사가 절차대로 사용을 촉진했다면 받지 못할 수 있으니 <a href="/blog/annual-leave-promotion-worker">연차촉진과 연차수당</a>을 확인하세요. 퇴사할 때는 남은 연차를 수당으로 정산받습니다. 기한이 지나도 받지 못했다면 <a href="/blog/wage-arrears-report-guide">임금체불 신고</a>를 할 수 있습니다.</p>
{A}
{faqh(F)}
<h2>함께 쓰는 도구</h2>{LK([('/tools/annual-leave','연차 계산기'),('/tools/severance','퇴직금 계산기'),('/tools/overtime-pay','연장근로수당 계산기'),('/tools/payslip','급여명세서 양식'),('/tools/resignation-checklist','퇴사 체크리스트')])}</div>"""
s=body(s,new);i=s.find('function calcALP(){');j=s.find('</script>',i);s=s[:i]+s[j:]
s=addjs(s,COM+r"""var sent=0;function go(){var p=(parseFloat($('mPay').value)||0)*10000,n=parseFloat($('unusedDays').value)||0,w=Math.min(40,parseFloat($('weekHrs').value)||40),o=$('aR');if(!p||!n){o.innerHTML='';return;}
var mh=w>=40?209:(w+w/40*8)*(365/7/12),dh=w>=40?8:w/5,hr=p/mh,dy=hr*dh,f=function(x){return Math.round(x).toLocaleString();};
o.innerHTML='<p class="big" style="margin:16px 0 6px">'+f(dy*n)+'원</p>'+row('1일 통상임금','약 '+f(dy)+'원')+row('통상시급','약 '+f(hr)+'원')+row('월 기준시간',Math.round(mh*10)/10+'시간')+row('못 쓴 연차',n+'일')+'<p style="margin:10px 0 0;color:#4b5571;font-size:.95rem">세금을 떼기 전 금액입니다.</p>'+(typeof alpNext==='function'?alpNext(n,p,w):'');
if(!sent){sent=1;try{gtag('event','tool_calc',{tool:'annual-leave-pay'});}catch(e){}}}
['mPay','unusedDays','weekHrs'].forEach(function(i){$(i).addEventListener('input',go);});""")
save('annual-leave-pay',s)

# ========== 인상률 ==========
s=load('raise');A=aside(s)
F=[('연봉 인상률은 어떻게 계산하나요?','(새 연봉 − 현재 연봉) ÷ 현재 연봉 × 100입니다. 3,600만 원에서 4,000만 원이 되면 약 11.1%입니다.'),
('인상률만 알 때 예전 연봉은 어떻게 구하나요?','인상 후 연봉을 (1 + 인상률)로 나눕니다. 10% 올라 4,400만 원이 됐다면 4,400 ÷ 1.1 = 4,000만 원입니다. 4,400에서 10%를 빼면 3,960만 원이 되어 틀립니다.'),
('이직할 때 인상률은 얼마가 적당한가요?','공식 기준은 없습니다. 직무와 회사 규모에 따라 차이가 크므로, 이 아래면 가지 않을 금액과 희망하는 금액 두 가지를 먼저 정하는 편이 낫습니다.'),
('인상률이 높은데 월급 차이가 작은 이유는 무엇인가요?','연봉이 오르면 세율과 4대보험료도 함께 늘어납니다. 새 연봉에 퇴직금이나 고정 연장수당이 포함됐는지도 확인하세요.')]
s=meta(s,'연봉 인상률 계산기 (인상 후 연봉·인상 전 연봉 역산)','현재 연봉과 새 연봉을 넣으면 인상률과 월급 차이가 나옵니다. 인상률로 새 연봉을 구하거나, 오른 연봉에서 예전 연봉을 거꾸로 계산할 수도 있습니다.','연봉 인상률 계산기','인상률, 인상 후 연봉, 인상 전 연봉을 모두 계산합니다. 월급이 얼마나 차이 나는지도 함께 나옵니다.','연봉 인상률 계산기',F)
R=[3,5,10,15]
tr=''.join(f'<tr><td>{c:,}</td>'+''.join(f'<td>{c*(100+r)//100:,}</td>' if c*(100+r)%100==0 else f'<td>{round(c*(100+r)/100):,}</td>' for r in R)+'</tr>' for c in range(3000,6001,500))
new=f"""<div class="t4"><div class="tt" role="tablist"><button type="button" role="tab" aria-selected="true">인상률</button><button type="button" role="tab" aria-selected="false">인상 후 연봉</button><button type="button" role="tab" aria-selected="false">인상 전 연봉</button></div>
<div class="tp on"><div class="g2"><label>현재 연봉 (만원)<input type="number" id="a1" inputmode="decimal" placeholder="예: 3600"></label><label>새 연봉 (만원)<input type="number" id="a2" inputmode="decimal" placeholder="예: 4000"></label></div></div>
<div class="tp"><div class="g2"><label>현재 연봉 (만원)<input type="number" id="b1" inputmode="decimal" placeholder="예: 3600"></label><label>인상률 (%)<input type="number" id="b2" inputmode="decimal" placeholder="예: 10"></label></div></div>
<div class="tp"><div class="g2"><label>인상 후 연봉 (만원)<input type="number" id="c1" inputmode="decimal" placeholder="예: 4400"></label><label>인상률 (%)<input type="number" id="c2" inputmode="decimal" placeholder="예: 10"></label></div></div>
<div id="rR" aria-live="polite"></div></div>
<div class="tool-seo"><h2>연봉 인상률 표</h2><div class="t4" style="margin-top:0"><table><thead><tr><th>현재 (만원)</th>{''.join(f'<th>{r}%</th>' for r in R)}</tr></thead><tbody>{tr}</tbody></table></div>
<h2>연봉 인상률은 어떻게 계산하나요?</h2><p><strong>인상률(%) = (새 연봉 − 현재 연봉) ÷ 현재 연봉 × 100</strong>입니다. 3,600만 원에서 4,000만 원이면 400 ÷ 3,600 × 100 = 약 11.1%입니다. 새 연봉은 현재 연봉 × (1 + 인상률), 예전 연봉은 새 연봉 ÷ (1 + 인상률)로 구합니다.</p>
<h2>인상률과 함께 확인할 것</h2><ul><li><strong>퇴직금:</strong> 연봉에 퇴직금이 포함돼 있으면 매달 받는 돈은 약 1/13 줄어듭니다.</li><li><strong>성과급:</strong> 정해진 연봉인지, 실적에 따라 달라지는 금액까지 더한 숫자인지 물어보세요.</li><li><strong>고정 연장수당:</strong> 포함돼 있으면 같은 연봉이라도 시간당 임금이 낮습니다.</li><li><strong>실수령액:</strong> 세금과 4대보험을 뗀 월급은 <a href="/tools/salary">연봉 실수령액 계산기</a>로 비교하세요.</li></ul>
<h2>이직할 때는 두 숫자를 먼저 정하세요</h2><p>이 아래면 가지 않을 금액과 희망하는 금액입니다. 먼저 말해야 한다면 하나의 숫자보다 범위로 말하고, 범위의 아래쪽을 희망하는 금액에 맞춥니다. 서류에 적을 때는 <a href="/blog/desired-salary-writing">희망연봉 적는 법</a>, 협상할 때는 <a href="/blog/job-change-salary-raise">이직 연봉 협상</a>을 참고하세요.</p>
{A}
{faqh(F)}
<h2>함께 쓰는 도구</h2>{LK([('/tools/salary','연봉 실수령액 계산기'),('/tools/severance','퇴직금 계산기'),('/tools/career-length','경력 계산기'),('/tools/career-description','경력기술서 양식'),('/tools/minimum-wage','시급 계산기')])}</div>"""
s=body(s,new)
i=s.find('function calc1(){');j=s.find('</script>',i);s=s[:i]+s[j:]
s=re.sub(r"function switchTab\(n\)\{.*?\n\}\n",'',s,count=1,flags=re.S)
s=addjs(s,COM+r"""var m=0,sent=0,V=function(i){var x=parseFloat($(i).value);return isNaN(x)?null:x;},f=function(x){return (Math.round(x*10)/10).toLocaleString();};
function go(){var a,b,o=$('rR');if(m===0){a=V('a1');b=V('a2');}else if(m===1){a=V('b1');b=a===null||V('b2')===null?null:a*(100+V('b2'))/100;}else{b=V('c1');a=b===null||V('c2')===null||V('c2')<=-100?null:b*100/(100+V('c2'));}
if(!a||b===null||a<=0||b<0){o.innerHTML='';return;}var r=(b-a)/a*100,s=function(x){return (x>0?'+':'')+x;};
o.innerHTML='<p class="big" style="margin:16px 0 6px">'+(m===0?s(Math.round(r*10)/10)+'%':f(m===1?b:a)+'만 원')+'</p>'+row('현재 연봉',f(a)+'만 원')+row('새 연봉',f(b)+'만 원')+row('차이',(b>a?'+':'')+f(b-a)+'만 원')+row('인상률',s(Math.round(r*100)/100)+'%')+row('월급 차이 (세전, 12개월)',(b>a?'+':'')+Math.round((b-a)*10000/12).toLocaleString()+'원')+(typeof raiseNext==='function'?raiseNext(r):'');
if(!sent){sent=1;try{gtag('event','tool_calc',{tool:'raise'});}catch(e){}}}
"""+TB+r"""tb.forEach(function(b,i){b.onclick=function(){m=i;tb.forEach(function(x,k){x.setAttribute('aria-selected',i===k);tp[k].classList.toggle('on',i===k);});go();};});['a1','a2','b1','b2','c1','c2'].forEach(function(i){$(i).addEventListener('input',go);});""")
save('raise',s)

# ========== 퇴직금: 날짜 하루 밀림 ==========
s=load('severance');n=s.count('.toISOString().slice(0,10)');s=s.replace("start.toISOString().slice(0,10)","ymdL(start)").replace("leave.toISOString().slice(0,10)","ymdL(leave)")
if 'function ymdL' not in s: s=s.replace('function calcSev','function ymdL(t){return t.getFullYear()+"-"+("0"+(t.getMonth()+1)).slice(-2)+"-"+("0"+t.getDate()).slice(-2);}\nfunction calcSev',1)
print('sev',n,s.count('ymdL('));save('severance',s)
