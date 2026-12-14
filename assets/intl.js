/* 몽글 다국어 공통 (T = 페이지 문자열, MG 엔진 사용) */
var MI={};
MI.ROMS=['Gap','Eul','Byeong','Jeong','Mu','Gi','Gyeong','Sin','Im','Gye'];
MI.ROMB=['ja','chuk','in','myo','jin','sa','o','mi','sin','yu','sul','hae'];
MI.EMO=['🐭','🐮','🐯','🐰','🐲','🐍','🐴','🐑','🐵','🐔','🐶','🐷'];
MI.ev=function(n,p){p=p||{};p.lang=T.lang;MG.ev(n,p);};
MI.bd=function(id){var v=MG.$(id).value,p=MG.parse(v);if(!p)return null;var l=MG.$(id+'Late');var i=MG.dayIdx(p[0],p[1],p[2],l&&l.checked);return{st:i%10,br:i%12,zb:MG.zodiac(p[0],p[1],p[2]),p:p};};
MI.pillar=function(st,br){return T.pillar.replace('{e}',T.el[MG.el(st)]).replace('{a}',T.ani[br]);};
MI.rom=function(st,br){return MI.ROMS[st]+'-'+MI.ROMB[br];};
MI.mon=function(m){try{return new Intl.DateTimeFormat(T.lang,{month:'long'}).format(new Date(Date.UTC(2027,m-1,15)));}catch(e){return m;}};
MI.share=function(title,text,url){var u=url||location.href;if(navigator.share){navigator.share({title:title,text:text,url:u}).catch(function(){});}
 else{try{navigator.clipboard.writeText(text+' '+u);}catch(e){}alert(T.ui.copied);}MI.ev('mi_share',{p:location.pathname});};
MI.card=function(o,text,url){o.cta=T.ui.tryToo;o.saved=T.ui.saved;o.kicker=o.kicker||T.name;MG.shareCard(o,text,url);MI.ev('mi_card',{p:o.path||''});};
// 구매 의사 측정 (해외 결제 연결 전)
MI.rsv=function(k){var done=MG.load('mi-rsv-'+k);return '<section class="card center" id="rsv-'+k+'"><p style="margin:0 0 10px"><b>'+T.ui.rsv_q+'</b></p>'+(done?'<p class="note">'+T.ui.rsv_thx+'</p>':'<div class="row"><button class="btn gold" style="flex:1" onclick="MI.rsvA(\''+k+'\',1)">'+T.ui.rsv_yes+'</button><button class="btn ghost" style="flex:1" onclick="MI.rsvA(\''+k+'\',0)">'+T.ui.rsv_no+'</button></div>')+'</section>';};
MI.rsvA=function(k,y){MG.save('mi-rsv-'+k,y?'1':'0');MI.ev('mi_reserve',{p:k,ans:y?'yes':'no'});MG.$('rsv-'+k).innerHTML='<p class="note" style="margin:0">'+(y?T.ui.rsv_thx:'🙂')+'</p>';};
MI.elrel=function(a,b){if(a===b)return[0,8];if((a+1)%5===b)return[1,14];if((b+1)%5===a)return[2,14];if((a+2)%5===b)return[3,0];return[4,0];};
MI.RS={same:4,liuhe:12,sanhe:10,chung:-10,wonjin:-7,none:2};
MI.score=function(A,B){var e=MI.elrel(MG.el(A.st),MG.el(B.st)),d=MG.brRel(A.br,B.br),z=MG.brRel(A.zb,B.zb),hap=((A.st-B.st+10)%10)===5;
 return{s:Math.max(52,Math.min(98,62+e[1]+MI.RS[d]+Math.round(MI.RS[z]/2)+(hap?4:0))),e:e[0],d:d,z:z};};
MI.mood=function(s){return s>=88?0:s>=78?1:s>=66?2:3;};
MI.enc=function(v){return btoa(v.split('-').reverse().join('.')).replace(/=/g,'');};
MI.dec=function(s){try{var d=atob(s).split('.').reverse().join('-');return MG.parse(d)?d:null;}catch(e){return null;}};
document.addEventListener('DOMContentLoaded',function(){var s=MG.$('langsel');if(s)s.addEventListener('change',function(){location.href=s.value;});});
