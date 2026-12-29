/* 결과 공유 카드: 1080x1350 이미지를 브라우저에서 그린다. 서버로 보내는 값 없음.
   jbCard({tool, path, kicker, big, line, viz, cta, foot, text, done}) */
(function(){
var W=1080,H=1350,L=88,R=W-88,F='"Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Noto Sans KR",sans-serif';
var INK='#131b36',PT='#2f54d8',SUB='#4b5571',BG='#eef2fb',LINE='#cfd8ee',PALE='#dbe3f7';
function ev(n,p){try{gtag('event',n,p);}catch(e){}}
function fnt(w,s){return w+' '+s+'px '+F;}
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
function T(c,s,x,y,w,z,col,al){c.font=fnt(w,z);c.fillStyle=col;c.textAlign=al||'left';c.fillText(s,x,y);}
/* 어절 단위 줄바꿈. 한 어절이 폭을 넘으면 글자를 줄인다 */
function wrap(c,s,w,z,max,lines){for(;;z-=4){c.font=fnt(w,z);var out=[],cur='',ok=true;String(s).split(' ').forEach(function(t){if(c.measureText(t).width>max)ok=false;var n=cur?cur+' '+t:t;if(c.measureText(n).width>max&&cur){out.push(cur);cur=t;}else cur=n;});out.push(cur);if((ok&&out.length<=lines)||z<=30)return {z:z,l:out.slice(0,lines)};}}
var V={
 grid:function(c,v,y,h){var n=v.d.length,co=n<=10?5:10,ro=Math.ceil(n/co),g=n<=10?22:12,s=Math.min((R-L-g*(co-1))/co,(h-g*(ro-1))/ro);y+=Math.max(0,(h-s*ro-g*(ro-1))/2-10);
  v.d.forEach(function(k,i){var x=L+(i%co)*(s+g),yy=y+Math.floor(i/co)*(s+g);rr(c,x,yy,s,s,s*.24);c.fillStyle=k?PT:'#fff';c.fill();if(!k){c.lineWidth=3;c.strokeStyle=LINE;c.stroke();}
   c.lineWidth=s*.085;c.lineCap=c.lineJoin='round';c.strokeStyle=k?'#fff':'#9aa6c6';c.beginPath();
   if(k){c.moveTo(x+s*.3,yy+s*.52);c.lineTo(x+s*.44,yy+s*.66);c.lineTo(x+s*.71,yy+s*.36);}else{c.moveTo(x+s*.36,yy+s*.36);c.lineTo(x+s*.64,yy+s*.64);c.moveTo(x+s*.64,yy+s*.36);c.lineTo(x+s*.36,yy+s*.64);}c.stroke();});},
 bars:function(c,v,y,h){var n=v.d.length,st=Math.min(h/n,108),lw=v.lw||230;v.d.forEach(function(b,i){var cy=y+st*i+st/2,on=i===v.hi,x=L+lw,w=R-x-96;
   T(c,b[0],L,cy+13,on?700:500,38,on?INK:SUB);rr(c,x,cy-15,w,30,15);c.fillStyle=PALE;c.fill();var p=Math.max(.05,Math.min(1,b[1]/(v.max||100)));rr(c,x,cy-15,w*p,30,15);c.fillStyle=on?PT:'#93a7e6';c.fill();T(c,b[2]!=null?b[2]:b[1],R,cy+13,700,38,on?PT:SUB,'right');});},
 months:function(c,v,y,h){var n=v.d.length,g=14,w=(R-L-g*(n-1))/n,m;y+=46;h-=46;m=h-62;v.d.forEach(function(b,i){var x=L+i*(w+g),op=b[1]!=null,bh=op?m*b[1]/5:m*.34;
   rr(c,x,y+m-bh,w,bh,12);if(op){c.fillStyle=b[1]>=4?PT:'#a9b9ec';c.fill();T(c,b[1],x+w/2,y+m-bh-14,700,30,b[1]>=4?PT:SUB,'center');}else{c.setLineDash([8,8]);c.lineWidth=3;c.strokeStyle='#b8c4e4';c.stroke();c.setLineDash([]);T(c,'?',x+w/2,y+m-bh/2+13,700,36,'#93a1c6','center');}
   T(c,b[0],x+w/2,y+h-8,600,30,op?INK:SUB,'center');});},
 hexa:function(c,v,y,h){var cx=W/2,cy=y+h/2,r=h/2-54,n=v.d.length,P=function(i,f){var a=-Math.PI/2+i*2*Math.PI/n;return [cx+r*f*Math.cos(a),cy+r*f*Math.sin(a)];};
  [1,.66,.33].forEach(function(f){c.beginPath();for(var i=0;i<n;i++)c.lineTo.apply(c,P(i,f));c.closePath();if(f===1){c.fillStyle='#fff';c.fill();}c.lineWidth=3;c.strokeStyle=LINE;c.stroke();});
  c.beginPath();v.d.forEach(function(b,i){c.lineTo.apply(c,P(i,Math.max(.06,b[1])));});c.closePath();c.fillStyle='rgba(47,84,216,.2)';c.fill();c.lineWidth=7;c.lineJoin='round';c.strokeStyle=PT;c.stroke();
  v.d.forEach(function(b,i){var q=P(i,1),on=v.hi.indexOf(i)>=0,al=Math.abs(q[0]-cx)<5?'center':q[0]>cx?'left':'right';T(c,b[0],q[0]+(al==='left'?22:al==='right'?-22:0),q[1]+(al==='center'?(q[1]<cy?-20:50):12),on?700:500,36,on?PT:SUB,al);});},
 image:function(c,v,y,h){var s=h,x=(W-s)/2;c.save();rr(c,x,y,s,s,44);c.clip();c.drawImage(v.im,x,y,s,s);c.restore();}
};
function draw(o){var cv=document.createElement('canvas');cv.width=W;cv.height=H;var c=cv.getContext('2d');c.textBaseline='alphabetic';
 c.fillStyle=BG;c.fillRect(0,0,W,H);
 T(c,o.kicker,L,140,600,42,SUB);
 var b=wrap(c,o.big,800,o.size||116,R-L,2),y=140+34;b.l.forEach(function(s){y+=b.z*1.16;T(c,s,L,y,800,b.z,INK);});
 if(o.line){var l=wrap(c,o.line,500,44,R-L,2);y+=20;l.l.forEach(function(s){y+=l.z*1.42;T(c,s,L,y,500,l.z,SUB);});}
 var top=y+64,bot=H-268;V[o.viz.t](c,o.viz,top,bot-top);
 c.fillStyle='#fff';c.fillRect(0,H-212,W,212);
 var q=wrap(c,o.cta,700,48,R-L,1);T(c,q.l[0],L,H-122,700,q.z,INK);T(c,'jobok.co.kr'+o.path,L,H-62,600,40,PT);
 if(o.foot)T(c,o.foot,R,H-62,500,28,'#6b7590','right');
 return cv;}
function ready(o){var s=[o.kicker,o.big,o.line||'',o.cta,o.foot||'',JSON.stringify(o.viz.d||''),'0123456789jobok.co.kr/?'].join('');
 var css=document.querySelector('link[href*="retendard"]')?Promise.resolve():new Promise(function(r){var k=document.createElement('link');k.rel='stylesheet';k.href='https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css';k.onload=k.onerror=r;document.head.appendChild(k);});
 var f=css.then(function(){return document.fonts&&document.fonts.load?Promise.all([500,600,700,800].map(function(w){return document.fonts.load(w+' 40px "Pretendard Variable"',s);})):0;});
 f=Promise.race([f,new Promise(function(r){setTimeout(r,2500);})]).catch(function(){});
 var im=o.viz.t!=='image'?Promise.resolve():new Promise(function(r,j){var i=new Image();i.onload=function(){o.viz.im=i;r();};i.onerror=j;i.src=o.viz.src;});
 return Promise.all([f,im]);}
var CSS='.jbc{border:0;padding:0;margin:auto;width:min(420px,calc(100vw - 32px));max-height:calc(100dvh - 32px);border-radius:24px;background:#fff;color:#131b36;font-family:"Pretendard Variable",Pretendard,sans-serif;overflow:auto;box-shadow:0 24px 60px rgba(19,27,54,.28)}.jbc::backdrop{background:rgba(19,27,54,.45)}.jbc__i{padding:18px}.jbc__h{display:flex;justify-content:space-between;align-items:center;margin:0 0 12px}.jbc__h b{font-size:1.06rem;font-weight:700}.jbc button{font-family:inherit;cursor:pointer;border:0;min-height:48px;border-radius:14px;font-size:1rem;font-weight:600}.jbc__x{background:none;color:#4b5571;padding:0 4px;min-height:44px!important}.jbc img{display:block;width:auto;max-width:100%;height:auto;max-height:calc(100dvh - 270px);aspect-ratio:4/5;margin:0 auto;border-radius:16px;background:#eef2fb;box-shadow:0 0 0 1px #dfe5f0}.jbc:focus{outline:0}.jbc__m{margin:10px 0 12px;font-size:.92rem;line-height:1.55;color:#4b5571;text-align:center}.jbc__b{display:grid;grid-template-columns:1fr 1fr;gap:8px}.jbc__p{background:#2f54d8;color:#fff;grid-column:1/-1}.jbc__s{background:#e9eefb;color:#2445b4}.jbc button:focus-visible{outline:3px solid #9db1f3;outline-offset:2px}';
var D,cur;
function box(){if(D)return D;var s=document.createElement('style');s.textContent=CSS;document.head.appendChild(s);D=document.createElement('dialog');D.className='jbc';D.tabIndex=-1;D.setAttribute('aria-label','결과 카드');
 D.innerHTML='<div class="jbc__i"><div class="jbc__h"><b>결과 카드</b><button type="button" class="jbc__x">닫기</button></div><img alt="" width="1080" height="1350"><p class="jbc__m" aria-live="polite"></p><div class="jbc__b"><button type="button" class="jbc__p">카톡·인스타로 보내기</button><button type="button" class="jbc__s" data-a="save">이미지 저장</button><button type="button" class="jbc__s" data-a="link">링크 복사</button></div></div>';
 document.body.appendChild(D);D.querySelector('.jbc__x').onclick=function(){D.close();};D.onclick=function(e){if(e.target===D)D.close();};return D;}
function msg(t){D.querySelector('.jbc__m').textContent=t;}
function fin(how){ev('share_card',{tool:cur.tool,how:how});if(cur.done){var f=cur.done;cur.done=null;f();}}
function copy(t){function old(){var a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';D.appendChild(a);a.select();var ok=false;try{ok=document.execCommand('copy');}catch(e){}a.remove();return ok?Promise.resolve():Promise.reject();}return navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(t).catch(old):old();}
window.jbCard=function(o){cur=o;var d=box(),im=d.querySelector('img'),go=d.querySelector('.jbc__p'),url='https://jobok.co.kr'+o.path+'?utm_source=share&utm_medium=card&utm_campaign='+o.tool,file=null;
 im.removeAttribute('src');im.alt=o.kicker+' '+o.big;msg('카드를 만드는 중입니다.');go.hidden=!navigator.share;if(!d.open){d.showModal?d.showModal():d.setAttribute('open','');d.focus();}ev('share_card_open',{tool:o.tool});
 ready(o).then(function(){var cv=draw(o);im.src=cv.toDataURL('image/png');msg(o.note||'친구에게 보내거나 이미지로 저장하세요.');cv.toBlob(function(b){if(b)try{file=new File([b],'jobok-'+o.tool+'.png',{type:'image/png'});}catch(e){}},'image/png');}).catch(function(){msg('카드를 만들지 못했습니다. 링크 복사를 눌러 주세요.');});
 go.onclick=function(){var p={title:o.kicker,text:o.text+'\n'+url};if(file&&navigator.canShare&&navigator.canShare({files:[file]}))p={files:[file],text:p.text};navigator.share(p).then(function(){fin('native');},function(e){if(e&&e.name!=='AbortError')msg('공유 창을 열지 못했습니다. 이미지를 길게 눌러 저장하세요.');});};
 d.querySelector('[data-a=save]').onclick=function(){var a=document.createElement('a');a.href=im.src;a.download='jobok-'+o.tool+'.png';a.click();msg('저장되지 않으면 이미지를 길게 눌러 저장하세요.');fin('save');};
 d.querySelector('[data-a=link]').onclick=function(){copy(o.text+'\n'+url).then(function(){msg('결과 문구와 링크를 복사했습니다.');fin('link');},function(){msg(url);});};
};
window.jbCard.draw=draw;window.jbCard.ready=ready;
})();
