/* 운세 유료 결과지 → 심화 리포트 신청 (수요 테스트, 2026-12-23)
   신청 정보는 진단과 같은 구글 시트(Apps Script)로 전송. type=deep_report_req */
(function(){
var URL_='https://script.google.com/macros/s/AKfycbzzQYHUZ1FA5WnVTlmRKCGhFLMq41uO7rkb6dpYXrSd3DKWM8pdApVhVERN9nyjCuvJ/exec';
var PRICE='19,000원', FAILS=0;
function ev(n,p){try{if(typeof gtag!=='undefined')gtag('event',n,p||{});}catch(e){}}
var CSS='.dr{margin:22px 0 0;padding:22px 20px;border-radius:16px;background:linear-gradient(160deg,#1c2142,#2b3266);color:#fff;text-align:left}'
+'.dr small{color:#f3d38a;font-weight:700;letter-spacing:.02em}.dr h3{margin:6px 0 8px!important;color:#fff!important;font-size:1.12rem!important;line-height:1.45}'
+'.dr ul{margin:0 0 12px;padding-left:18px}.dr li{color:rgba(255,255,255,.88)!important;font-size:.9rem;line-height:1.75}'
+'.dr-p{display:flex;align-items:baseline;gap:8px;margin:4px 0 12px}.dr-p b{font-size:1.35rem;color:#f3d38a;white-space:nowrap}.dr-p span{font-size:.8rem;color:rgba(255,255,255,.65)}'
+'.dr-btn:disabled{opacity:.6;cursor:wait}.dr-btn{display:block;width:100%;padding:14px;border:0;border-radius:12px;background:#f3d38a;color:#1c2142;font-weight:800;font-size:1rem;cursor:pointer}'
+'.dr-f{display:none;margin-top:12px}.dr-f label{display:block;margin:10px 0 4px;font-size:.82rem;color:rgba(255,255,255,.8)}'
+'.dr-f input[type=email],.dr-f input[type=text],.dr-f textarea{width:100%;box-sizing:border-box;padding:11px 12px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff;font-size:.92rem}'
+'.dr-f textarea{min-height:70px;resize:vertical}.dr-c{display:flex;gap:8px;align-items:flex-start;margin:12px 0;font-size:.78rem;line-height:1.6;color:rgba(255,255,255,.75)}.dr-c a{color:#f3d38a}'
+'.dr-msg{margin:10px 0 0;font-size:.85rem;color:#f3d38a}.dr-ok{padding:14px;border-radius:12px;background:rgba(243,211,138,.12);line-height:1.7;font-size:.9rem}';
function css(){if(document.getElementById('drCss'))return;var s=document.createElement('style');s.id='drCss';s.textContent=CSS;document.head.appendChild(s);}
window.deepReportHTML=function(src){
  css();
  var done=false;try{done=localStorage.getItem('dr-req')==='1';}catch(e){}
  setTimeout(function(){ev('deep_report_view',{src:src});},0);
  if(done) return '<div class="dr" id="drBox"><small>✦ 심화 리포트</small><div class="dr-ok">신청이 접수되어 있습니다. 2일 안에 이메일로 결제 안내와 작성 일정을 보내 드립니다.</div></div>';
  return '<div class="dr" id="drBox" data-src="'+src+'"><small>✦ 더 깊게 보고 싶다면</small>'
  +'<h3>내 상황을 넣어 직접 풀어 주는<br>2027 취업 심화 리포트</h3>'
  +'<ul><li>지원하려는 직무·회사와 지금 단계(서류·면접·대기)를 반영</li>'
  +'<li>2027년 월별로 어디에 힘을 줄지 구체적인 일정표</li>'
  +'<li>내 성향에서 나오는 자소서 소재와 면접 강점 문장</li>'
  +'<li>지금 고민 한 가지에 대한 인사담당자 관점 답변</li></ul>'
  +'<div class="dr-p"><b>'+PRICE+'</b><span>신청 후 2일 안에 이메일로 결제 안내 · 결제 확인 후 작성해 PDF로 발송</span></div>'
  +'<button type="button" class="dr-btn" onclick="drOpen()">심화 리포트 신청하기</button>'
  +'<div class="dr-f" id="drForm">'
  +'<label for="drEmail">받을 이메일 (필수)</label><input type="email" id="drEmail" placeholder="name@example.com" autocomplete="email">'
  +'<label for="drTarget">지원하려는 직무·회사 (선택)</label><input type="text" id="drTarget" maxlength="120" placeholder="예: 식품 회사 마케팅">'
  +'<label for="drWorry">가장 궁금한 것 한 가지 (선택)</label><textarea id="drWorry" maxlength="500" placeholder="예: 상반기 공채와 수시 중 어디에 집중할지"></textarea>'
  +'<div class="dr-c"><input type="checkbox" id="drAgree"><label for="drAgree" style="margin:0;color:inherit;font-size:inherit">[필수] 이메일·생년월일·입력 내용을 리포트 작성과 결제 안내에 쓰는 데 동의합니다. 보유 기간은 발송 후 6개월이며, 결제하지 않으면 안내 1회 후 30일 안에 파기합니다. <a href="/privacy#pv-deep" target="_blank">자세히</a></label></div>'
  +'<button type="button" class="dr-btn" id="drSend" onclick="drSubmit()">신청 보내기</button><p class="dr-msg" id="drMsg"></p></div></div>';
};
window.drOpen=function(){var f=document.getElementById('drForm');if(f){f.style.display='block';var e=document.getElementById('drEmail');if(e)e.focus();}ev('deep_report_open');};
window.drSubmit=function(){
  var g=function(i){var x=document.getElementById(i);return x?(x.value||'').trim():'';};
  var m=document.getElementById('drMsg'), em=g('drEmail');
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)){m.textContent='이메일 주소를 확인해 주세요.';return;}
  if(!document.getElementById('drAgree').checked){m.textContent='필수 동의에 체크해 주세요.';return;}
  var box=document.getElementById('drBox'), src=box?box.getAttribute('data-src'):'';
  var birth=g('jfBirth')||g('sjBirth')||g('birth')||'';
  var now=new Date().toISOString();
  var data={timestamp:now,type:'deep_report_req',personalInfo:{email:em,jobPeriod:'[심화리포트 신청 '+PRICE+']',consent:'Y'},
    totalScore:0,grade:'',sectionScores:[],sectionNames:[],answers:{},
    openAnswers:{41:'생년월일 '+birth+' | 동의 '+now,42:'직무·회사 '+g('drTarget'),43:'궁금한 것 '+g('drWorry')},
    userAgent:navigator.userAgent,referrer:'deep_report:'+src};
  var btn=document.getElementById('drSend'); if(btn){btn.disabled=true;btn.textContent='보내는 중…';}
  m.textContent='';
  var ctl=window.AbortController?new AbortController():null, tm=setTimeout(function(){if(ctl)ctl.abort();},15000);
  fetch(URL_,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(data),signal:ctl?ctl.signal:undefined})
  .then(function(r){return r.json();})
  .then(function(j){clearTimeout(tm); if(!j||j.status!=='success') throw new Error((j&&j.message)||'save');
    try{localStorage.setItem('dr-req','1');}catch(e){}
    ev('deep_report_submit',{src:src});
    if(box) box.innerHTML='<small>✦ 심화 리포트</small><div class="dr-ok"><b>신청이 접수됐습니다.</b><br>'+em.replace(/</g,'&lt;')+' 로 2일 안에 결제 안내와 작성 일정을 보내 드립니다. 메일이 안 보이면 스팸함도 확인해 주세요.</div>';
  })
  .catch(function(err){clearTimeout(tm); FAILS++;
    ev('deep_report_fail',{src:src,n:FAILS});
    if(btn){btn.disabled=false;btn.textContent='다시 보내기';}
    m.innerHTML=FAILS<2?'신청이 저장되지 않았습니다. 잠시 뒤 다시 보내 주세요.'
      :'신청이 저장되지 않았습니다. <a href="https://open.kakao.com/o/sTpjuoQh" target="_blank" rel="noopener" style="color:#f3d38a">카카오 문의</a>로 이메일을 남겨 주시면 직접 안내해 드립니다.';
  });
};
})();
/* 2026-12-29 구매자 다음 단계(교차 연결) + 친구에게 보내기 */
(function(){
var orig=window.deepReportHTML;
function ev(n,p){try{if(typeof gtag!=='undefined')gtag('event',n,p||{});}catch(e){}}
window.jfGift=function(src){
  ev('fortune_gift_share',{src:src});
  var u=location.origin+location.pathname+'?utm_source=gift&utm_medium=share&utm_campaign='+src;
  var t='2027 합격운 좋은 달, 생년월일만 넣으면 무료로 나와. 너도 봐봐';
  if(navigator.share){navigator.share({title:'2027 취업운',text:t,url:u}).catch(function(){});}
  else if(navigator.clipboard){navigator.clipboard.writeText(t+' '+u).then(function(){alert('링크를 복사했습니다. 카톡에 붙여 넣어 보내세요.');});}
  else prompt('링크를 복사하세요',u);
};
function nextHTML(src){
  var A='style="display:block;padding:14px 16px;border:1.5px solid #e8dcc0;border-radius:14px;background:#fffaf0;color:#2b2b2b;text-decoration:none;margin:0 0 10px"';
  return '<div id="buy-next" style="margin:22px 0 0">'
   +'<div style="font-size:.78rem;font-weight:800;color:#a8741f;margin-bottom:6px">✦ 합격운 좋은 달에 맞춰 준비하기</div>'
   +'<a '+A+' href="/aptitude?utm_source=fortune_next&utm_campaign='+src+'" onclick="if(typeof gtag!==\'undefined\')gtag(\'event\',\'fortune_next_click\',{to:\'aptitude\',src:\''+src+'\'});"><b>인적성, 내 약한 영역부터</b><br><span style="font-size:.86rem;color:#666">대기업 적성 유형 100문항을 무료로 풀고 약한 영역을 확인합니다 →</span></a>'
   +'<a '+A+' href="/tools/interview-review?utm_source=fortune_next&utm_campaign='+src+'" onclick="if(typeof gtag!==\'undefined\')gtag(\'event\',\'fortune_next_click\',{to:\'interview\',src:\''+src+'\'});"><b>면접 본 뒤, 막힌 질문 정리</b><br><span style="font-size:.86rem;color:#666">면접 복기 테스트로 다음 면접에서 다시 나올 질문을 짚습니다 →</span></a>'
   +'<button type="button" onclick="jfGift(\''+src+'\')" style="display:block;width:100%;padding:13px;border:0;border-radius:12px;background:#2b2b2b;color:#fff;font-weight:800;font-size:.95rem;cursor:pointer;margin-top:4px">🎁 친구에게 2027 합격운 보내기</button>'
   +'<div style="text-align:center;font-size:.76rem;color:#888;margin-top:6px">무료 결과 링크가 전달됩니다</div></div>';
}
window.deepReportHTML=function(src){return (orig?orig(src):'')+nextHTML(src);};
})();
