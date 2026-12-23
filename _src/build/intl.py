import json, importlib
from common import SITE, GA, MASCOT, TG, TODAY

LANGS = ['en', 'ja', 'zh', 'es', 'pt', 'id', 'vi', 'th', 'tr']
HL = {'zh': 'zh-Hant'}
LN = {'en': 'English', 'ja': '日本語', 'es': 'Español', 'pt': 'Português', 'tr': 'Türkçe', 'zh': '繁體中文', 'id': 'Bahasa Indonesia', 'vi': 'Tiếng Việt', 'th': 'ไทย'}
D = {l: importlib.import_module('i18n_' + l).D for l in LANGS}
SLUGS = ['', 'saju', 'compatibility', 'korean-name', 'past-life', '2027']
TABS = ['', 'saju', 'compatibility', 'korean-name', '2027']
KO = {'': '/', 'saju': '/saju', 'compatibility': '/gunghap', 'past-life': '/test/past-life'}
SUB = {'en': ['Your zodiac animal & day pillar', 'Gunghap love score', 'Hangul name by birthday', 'Who were you in Joseon?', 'Year of the Red Sheep'],
 'ja': ['干支と日柱がわかる', '宮合で相性を点数に', '誕生日でハングル名', '朝鮮時代のあなたは？', '赤い羊の年の運勢'],
 'es': ['Tu animal y pilar del día', 'Puntaje de pareja gunghap', 'Tu nombre en hangul', '¿Quién eras en Joseon?', 'Año de la Oveja Roja'],
 'pt': ['Seu animal e pilar do dia', 'Nota de casal gunghap', 'Seu nome em hangul', 'Quem você era em Joseon?', 'Ano da Ovelha Vermelha'],
 'tr': ['Burcun ve gün sütunun', 'Gunghap çift puanı', 'Hangul ile ismin', 'Joseon’da kimdin?', 'Kırmızı Koyun yılı'],
 'zh': ['看你的生肖和日柱', '宮合契合度分數', '生日韓文名字', '朝鮮時代的你是？', '紅羊年運勢'],
 'id': ['Shio & pilar harimu', 'Skor kecocokan gunghap', 'Namamu dalam Hangul', 'Siapa kamu di Joseon?', 'Tahun Domba Merah'],
 'vi': ['Con giáp & trụ ngày', 'Điểm hợp đôi gunghap', 'Tên bạn bằng Hangul', 'Bạn là ai thời Joseon?', 'Năm Cừu Đỏ'],
 'th': ['ปีนักษัตรและเสาวันเกิด', 'คะแนนดวงคู่กุงฮับ', 'ชื่อคุณเป็นฮันกึล', 'ชาติที่แล้วในโชซอน?', 'ปีแพะแดง']}
ETSY = 'https://www.etsy.com/shop/GAMSAstudio'
# 생일 이름 게임 (Hangul, romanization)
SUR = [('박', 'Park'), ('김', 'Kim'), ('신', 'Shin'), ('최', 'Choi'), ('송', 'Song'), ('강', 'Kang'), ('한', 'Han'), ('이', 'Lee'), ('성', 'Sung'), ('정', 'Jung')]
MON = [('용', 'Yong'), ('지', 'Ji'), ('제', 'Je'), ('혜', 'Hye'), ('동', 'Dong'), ('시', 'Si'), ('하', 'Ha'), ('효', 'Hyo'), ('수', 'Su'), ('은', 'Eun'), ('현', 'Hyun'), ('라', 'Ra')]
DAY = [('철', 'cheol'), ('후', 'hoo'), ('민', 'min'), ('연', 'yeon'), ('아', 'a'), ('우', 'woo'), ('원', 'won'), ('훈', 'hoon'), ('빈', 'bin'), ('희', 'hee'), ('윤', 'yoon'), ('준', 'joon'), ('영', 'young'), ('경', 'kyung'), ('서', 'seo'), ('율', 'yul'), ('호', 'ho'), ('주', 'joo'), ('혁', 'hyuk'), ('람', 'ram'), ('나', 'na'), ('린', 'rin'), ('별', 'byeol'), ('솔', 'sol'), ('겸', 'gyeom'), ('온', 'on'), ('담', 'dam'), ('찬', 'chan'), ('인', 'in'), ('건', 'geon'), ('슬', 'seul')]


def url(l, s):
    return f'{SITE}/{l}/' + s


def path(l, s):
    return f'/{l}/' + s


def ipage(l, s, body, js='', extra_t=None):
    d = D[l]
    P = d['pages'][s or 'home']
    title, desc, h1 = P['title'], P['desc'], P['h1']
    faq = P.get('faq')
    u = url(l, s)
    alts = ''.join(f'<link rel="alternate" hreflang="{HL.get(x, x)}" href="{url(x, s)}">' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url("en", s)}">'
    if s in KO:
        alts += f'<link rel="alternate" hreflang="ko" href="{SITE}{KO[s]}">'
    ld = [{"@context": "https://schema.org", "@type": "WebApplication" if s else "WebSite", "name": h1 if s else d['name'], "url": u, "inLanguage": l, "description": desc,
           **({"applicationCategory": "LifestyleApplication", "operatingSystem": "All", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}} if s else {})}]
    if s:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": d['name'], "item": url(l, '')},
            {"@type": "ListItem", "position": 2, "name": d['nav'][s], "item": u}]})
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ldh = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    nav = ''.join(f'<a href="{path(l, x)}">{d["nav"][x or "home"]}</a>' for x in SLUGS)
    EM = {'': '🏠', 'saju': '🌙', 'compatibility': '💞', 'korean-name': '🇰🇷', '2027': '🐑'}
    tab = ''.join(f'<a href="{path(l, x)}"><span>{EM[x]}</span>{d["nav"][x or "home"]}</a>' for x in TABS)
    sel = '<select id="langsel" aria-label="' + d['ui']['lang'] + '" class="langsel">' + ''.join(f'<option value="{path(x, s)}"{" selected" if x == l else ""}>{LN[x]}</option>' for x in LANGS) + (f'<option value="{KO[s]}">한국어</option>' if s in KO else '<option value="/">한국어</option>') + '</select>'
    crumb = f'<div class="crumb"><a href="{path(l, "")}">{d["ui"]["home"]}</a> › <a href="{u}">{d["nav"][s]}</a></div>' if s else ''
    faqh = ('<section class="card faq"><h2>' + d['ui']['faq'] + '</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>') if faq else ''
    about = f'<section class="card prose">{P["about"]}</section>' if P.get('about') else ''
    T = {'lang': l, 'name': d['name'], 'ui': d['ui'], 'ani': d['ani'], 'el': d['el'], 'col': d['col'], 'pillar': d['pillar']}
    if extra_t:
        T.update(extra_t)
    flinks = ''.join(f'<a href="{path(x, s)}" hreflang="{HL.get(x, x)}">{LN[x]}</a>' for x in LANGS) + '<a href="/" hreflang="ko">한국어</a>'
    return f'''<!DOCTYPE html>
<html lang="{HL.get(l, l)}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{u}">{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{d['name']}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{u}"><meta property="og:image" content="{SITE}/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{d['locale']}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#f6eee1">
<meta name="google-site-verification" content="tyzMlyTqUZjNMoar2ssAm8Mp-3mXF2uvJRkgolnlAYs">
<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" media="print" onload="this.media='all'">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Batang:wght@700&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Batang:wght@700&display=swap"></noscript>
<link rel="stylesheet" href="/assets/style.css">
{ldh}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}',(function(){{var q=new URLSearchParams(location.search),u=[];q.forEach(function(v,k){{if(k.indexOf('utm_')===0)u.push(k+'='+encodeURIComponent(v));}});var r=document.referrer;if(r.indexOf(location.origin)===0)r=r.split(/[?#]/)[0];return {{page_location:location.origin+location.pathname+(u.length?'?'+u.join('&'):''),page_referrer:r,content_group:'intl-{l}'}};}})());</script>
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="{path(l, '')}">{TG}{d['name']}</a><nav class="menu">{nav}</nav>{sel}</div></header>
<main class="wrap">{crumb}
<div class="hero"><h1>{h1}</h1></div>
<p class="center" style="color:var(--sub);margin-top:-14px">{P['lead']}</p>
{body}
{about}
{faqh}
</main>
<footer><div class="wrap"><div>{MASCOT.replace('<svg ', '<svg style="width:40px;height:40px" ')}</div><div class="flang">{flinks}</div><p>{d['ui']['disc']}</p><p>© 2026 {d['name']}</p></div></footer>
<nav class="tabbar">{tab}</nav>
<script src="/assets/core.js"></script><script src="/assets/intl.js"></script>
<script>var T={json.dumps(T, ensure_ascii=False)};</script>
{js}
</body></html>'''


def birth(l, id):
    u = D[l]['ui']
    return f'<label class="f" for="{id}">{u["birth"]}</label><input class="in" type="date" id="{id}" min="1920-01-01" max="2026-12-31"><label class="chk"><input type="checkbox" id="{id}Late"> {u["late"]}</label>'


def img(n, cls='hero-img', alt=''):
    return f'<img src="/img/{n}.webp" class="{cls}" alt="{alt}" loading="lazy" decoding="async">'


def tiles(l, skip=''):
    d = D[l]
    items = [('saju', 'mg-hi', 't-lav'), ('compatibility', 'p-gh', 't-pink'), ('korean-name', 'mg-love', 't-mint'), ('past-life', 'pl-king', 't-yel'), ('2027', 'z7', 't-pink')]
    return '<div class="grid">' + ''.join(f'<a class="tile {c}" href="{path(l, s)}">{img(i, "tile-img")}<b>{d["nav"][s]}</b><small>{SUB[l][n]}</small></a>' for n, (s, i, c) in enumerate(items) if s != skip) + '</div>'


def home(l):
    d = D[l]
    body = f'<div class="center">{img("mg-hi")}</div>' + tiles(l)
    return ipage(l, '', body)


def saju(l):
    P = D[l]['pages']['saju']
    body = f'<div class="center">{img("mg-hi")}</div><section class="card">{birth(l, "b")}<div style="margin-top:14px"><button class="btn w" onclick="run()">{D[l]["ui"]["go"]}</button></div></section><div id="out"></div>'
    t = {'dm': D[l]['dm'], 'br': D[l]['br'], 'P': {k: P[k] for k in ['zod', 'dp', 'dmh', 'brh', 'colh', 'ipchun', 'h1']}, 'tiles': tiles(l, 'saju')}
    js = r'''<script>
function run(){var A=MI.bd('b');if(!A){alert(T.ui.err);return;}MG.rememberBirth(MG.$('b').value,MG.$('bLate').checked);
 var dm=T.dm[A.st],e=MG.el(A.st);window._r=A;
 var h='<div class="card fade"><div class="big">'+MG.img('z'+A.zb,'res-img')+'<small>'+T.P.zod+'</small><b>'+MI.EMO[A.zb]+' '+T.ani[A.zb]+'</b></div><p class="note center">'+T.P.ipchun+'</p></div>'
 +'<div class="card fade"><div class="big">'+MG.img('z'+A.br,'res-img')+'<small>'+T.P.dp+'</small><b>'+MI.pillar(A.st,A.br)+'</b><small>'+MG.HS[A.st]+MG.HB[A.br]+' · '+MI.rom(A.st,A.br)+'</small></div>'
 +'<h3 style="margin-top:16px">'+MG.DM[A.st].e+' '+T.P.dmh+' — '+T.el[e]+' · '+dm[0]+'</h3><p>'+dm[1].map(function(k){return '<span class="tag">#'+k+'</span>';}).join(' ')+'</p><p>'+dm[2]+'</p>'
 +'<h3>🏠 '+T.P.brh+'</h3><p>'+T.br[A.br]+'</p>'
 +'<h3>🎨 '+T.P.colh+'</h3><p><span style="display:inline-block;width:16px;height:16px;border-radius:50%;background:'+MG.ELC[e]+';vertical-align:middle"></span> '+T.col[e]+'</p>'
 +'<div class="row" style="margin-top:12px"><button class="btn share" style="flex:1" onclick="card()">'+T.ui.card+'</button><button class="btn ghost" style="flex:1" onclick="sh()">'+T.ui.link+'</button></div></div>'
 +MI.rsv('saju')+'<section class="card"><h3>'+T.ui.more+'</h3>'+T.tiles+'</section>';
 MG.$('out').innerHTML=h;MG.$('out').scrollIntoView({behavior:'smooth'});MI.ev('mi_saju',{st:A.st,br:A.br});}
function card(){var A=window._r;MI.card({img:'/img/z'+A.br+'.webp',title:MI.pillar(A.st,A.br),sub:MG.HS[A.st]+MG.HB[A.br]+' · '+MI.rom(A.st,A.br),lines:T.dm[A.st][1].map(function(k){return '#'+k;}),path:location.pathname},T.P.h1,location.origin+location.pathname+'?from=share');}
function sh(){var A=window._r;MI.share(T.P.h1,MI.pillar(A.st,A.br)+' ✨',location.origin+location.pathname+'?from=share');}
document.addEventListener('DOMContentLoaded',function(){MG.fillBirth('b','bLate');});
</script>'''
    return ipage(l, 'saju', body, js, t)


def compat(l):
    d = D[l]
    P = d['pages']['compatibility']
    body = f'<div class="center">{img("p-gh")}</div><div id="inv"></div><section class="card"><h3 class="mt0">💗 {d["ui"]["you"]}</h3>{birth(l, "ga")}<h3>💙 {d["ui"]["partner"]}</h3>{birth(l, "gb")}<div style="margin-top:14px"><button class="btn w" onclick="run(1)">{d["ui"]["go2"]}</button></div></section><div id="out"></div>'
    t = {'rel': d['rel'], 'relt': d['relt'], 'erel': d['erel'], 'mood': d['mood'], 'P': {k: P[k] for k in ['score', 'eh', 'dh', 'zh', 'h1']}, 'tiles': tiles(l, 'compatibility')}
    js = r'''<script>
function run(sc){var A=MI.bd('ga'),B=MI.bd('gb');if(!A||!B){if(sc)alert(T.ui.err2);return;}MG.rememberBirth(MG.$('ga').value,MG.$('gaLate').checked);
 var r=MI.score(A,B),m=MI.mood(r.s);window._s=r.s;
 var h='<div class="card fade"><div class="big"><div class="row" style="justify-content:center;gap:0">'+MG.img('z'+A.zb,'','').replace('class=""','style="width:96px;height:96px"')+'<span style="font-size:1.8rem;align-self:center">💞</span>'+MG.img('z'+B.zb,'','').replace('class=""','style="width:96px;height:96px"')+'</div><small>'+MI.pillar(A.st,A.br)+' × '+MI.pillar(B.st,B.br)+'</small><b>'+r.s+' '+T.P.score+'</b><small>'+T.mood[m]+'</small><div class="bar" style="max-width:280px;margin:8px auto"><i style="width:'+r.s+'%"></i></div></div>'
 +'<h3 style="margin-top:16px">🌿 '+T.P.eh+' — '+T.erel[r.e][0]+'</h3><p>'+T.el[MG.el(A.st)]+' × '+T.el[MG.el(B.st)]+'. '+T.erel[r.e][1]+'</p>'
 +'<h3>🏠 '+T.P.dh+' — '+T.rel[r.d]+'</h3><p>'+T.relt[r.d]+'</p>'
 +'<h3>'+MI.EMO[A.zb]+MI.EMO[B.zb]+' '+T.P.zh+' — '+T.ani[A.zb]+' × '+T.ani[B.zb]+' · '+T.rel[r.z]+'</h3><p>'+T.relt[r.z]+'</p>'
 +'<div class="row" style="margin-top:12px"><button class="btn share" style="flex:1" onclick="card()">'+T.ui.card+'</button><button class="btn" style="flex:1" onclick="inv()">💌 '+T.ui.link+'</button></div></div>'
 +MI.rsv('compat')+'<section class="card"><h3>'+T.ui.more+'</h3>'+T.tiles+'</section>';
 MG.$('out').innerHTML=h;if(sc)MG.$('out').scrollIntoView({behavior:'smooth'});MI.ev('mi_compat',{s:r.s});}
function card(){MI.card({img:'/img/p-gh.webp',title:window._s+' '+T.P.score,sub:T.mood[MI.mood(window._s)],lines:[T.P.h1],path:location.pathname},T.P.h1+' '+window._s,location.origin+location.pathname+'?from=share');}
function inv(){var v=MG.$('ga').value;MI.share(T.P.h1,T.P.h1+' 💞',location.origin+location.pathname+(v?'?i='+MI.enc(v):''));MI.ev('mi_invite');}
document.addEventListener('DOMContentLoaded',function(){var q=new URLSearchParams(location.search).get('i'),d=q&&MI.dec(q);
 if(d){MG.$('gb').value=d;MI.ev('mi_invited');}MG.fillBirth('ga','gaLate');if(d&&MG.$('ga').value)run(0);});
</script>'''
    return ipage(l, 'compatibility', body, js, t)


def kname(l):
    d = D[l]
    P = d['pages']['korean-name']
    body = f'<div class="center">{img("mg-love")}</div><section class="card">{birth(l, "b").split("<label class=\"chk\">")[0]}<div style="margin-top:14px"><button class="btn w" onclick="run()">{d["ui"]["go"]}</button></div></section><div id="out"></div>'
    t = {'SUR': SUR, 'MON': MON, 'DAY': DAY, 'P': {k: P[k] for k in ['res', 'how', 'note', 'etsy_h', 'etsy_p', 'etsy_btn', 'h1']}, 'etsy': ETSY + '?utm_source=mongle&utm_medium=referral&utm_campaign=korean-name-' + l, 'tiles': tiles(l, 'korean-name')}
    js = r'''<script>
function run(){var p=MG.parse(MG.$('b').value);if(!p){alert(T.ui.err);return;}
 var s=T.SUR[p[0]%10],m=T.MON[p[1]-1],dd=T.DAY[p[2]-1],ko=s[0]+m[0]+dd[0],ro=s[1]+' '+m[1]+'-'+dd[1];window._n=[ko,ro];
 MG.$('out').innerHTML='<div class="card fade"><div class="big"><small>'+T.P.res+'</small><b style="font-size:3rem">'+ko+'</b><small>'+T.P.how+': '+ro+'</small></div>'
 +'<p class="note center" style="margin-top:12px">'+T.P.note+'</p><div class="row"><button class="btn share" style="flex:1" onclick="card()">'+T.ui.card+'</button><button class="btn ghost" style="flex:1" onclick="sh()">'+T.ui.link+'</button></div></div>'
 +'<section class="card center" style="background:#fbf0e3"><h3 class="mt0">🖌️ '+T.P.etsy_h+'</h3><p>'+T.P.etsy_p+'</p><a class="btn gold w" href="'+T.etsy+'" target="_blank" rel="noopener" onclick="MI.ev(\'mi_etsy\')">'+T.P.etsy_btn+'</a></section>'
 +'<section class="card"><h3>'+T.ui.more+'</h3>'+T.tiles+'</section>';
 MG.$('out').scrollIntoView({behavior:'smooth'});MI.ev('mi_kname');}
function card(){var n=window._n;MI.card({img:'/img/mg-love.webp',title:n[0],sub:n[1],lines:[T.P.h1],path:location.pathname},T.P.res+' '+n[0]+' ('+n[1]+')',location.origin+location.pathname+'?from=share');}
function sh(){var n=window._n;MI.share(T.P.h1,T.P.res+' '+n[0]+' ('+n[1]+') ✨',location.origin+location.pathname+'?from=share');}
</script>'''
    return ipage(l, 'korean-name', body, js, t)


def past(l):
    d = D[l]
    P = d['pages']['past-life']
    body = f'<section class="card" id="box"><div class="center">{img("pl-king")}<button class="btn w" onclick="start()">{P["start"]}</button><p class="note">{P["count"]}</p></div></section>'
    IM = {'king': 'pl-king', 'general': 'pl-general', 'scholar': 'pl-scholar', 'doctor': 'pl-doctor', 'painter': 'pl-painter', 'innkeeper': 'pl-innkeeper', 'merchant': 'pl-merchant', 'police': 'pl-police'}
    t = {'Q': P['q'], 'R': P['r'], 'IM': IM, 'P': {k: P[k] for k in ['mine', 'friend', 'again', 'then', 'h1']}, 'tiles': tiles(l, 'past-life')}
    js = r'''<script>
var i=0,sc={};
function start(){i=0;sc={};MI.ev('mi_pl_start');q();}
function q(){var x=T.Q[i];MG.$('box').innerHTML='<div class="fade"><div class="note">'+(i+1)+' / '+T.Q.length+'</div><div class="prog"><i style="width:'+(i/T.Q.length*100)+'%"></i></div><div class="q"><div class="qt">'+x[0]+'</div>'+x[1].map(function(o){return '<button class="opt" onclick="ans(\''+o[1]+'\')">'+o[0]+'</button>';}).join('')+'</div></div>';}
function ans(k){sc[k]=(sc[k]||0)+1;i++;if(i<T.Q.length)q();else{var b=Object.keys(sc).sort(function(a,c){return sc[c]-sc[a];})[0];history.replaceState(null,'','?r='+b);show(b,true);}}
function show(k,mine){var r=T.R[k];if(!r)return;
 MG.$('box').innerHTML='<div class="fade">'+(mine?'':'<p class="center note">'+T.P.friend+'</p>')+'<div class="big">'+MG.img(T.IM[k],'res-img',r[1])+'<small>'+T.P.mine+'</small><b>'+r[0]+' '+r[1]+'</b></div><p style="margin-top:14px">'+r[2]+'</p>'
 +(mine?'<div class="row"><button class="btn share" style="flex:1" onclick="card(\''+k+'\')">'+T.ui.card+'</button><button class="btn ghost" style="flex:1" onclick="sh(\''+k+'\')">'+T.ui.link+'</button></div>':'<button class="btn w" onclick="start()">'+T.P.again+'</button>')
 +'<h3 style="margin-top:18px">'+T.P.then+'</h3>'+T.tiles+'</div>';if(mine)MI.ev('mi_pl_done',{r:k});}
function card(k){var r=T.R[k];MI.card({img:'/img/'+T.IM[k]+'.webp',kicker:T.P.h1,title:r[0]+' '+r[1],sub:T.P.mine,lines:[],path:location.pathname},T.P.mine+' '+r[1],location.origin+location.pathname+'?r='+k);}
function sh(k){MI.share(T.P.h1,T.P.mine+' '+T.R[k][1]+' 👑',location.origin+location.pathname+'?r='+k);}
document.addEventListener('DOMContentLoaded',function(){var r=new URLSearchParams(location.search).get('r');if(r&&T.R[r])show(r,false);});
</script>'''
    return ipage(l, 'past-life', body, js, t)


def y2027(l):
    d = D[l]
    P = d['pages']['2027']
    grid = '<div class="grid g4">' + ''.join(f'<button class="tile" style="border:0;cursor:pointer" onclick="show({k})">{img("z" + str(k), "tile-img")}<b>{d["ani"][k]}</b></button>' for k in range(12)) + '</div>'
    body = f'<section class="card"><h2 class="mt0">{P["pick"]}</h2>{grid}<p class="note center" style="margin:14px 0 6px">{P["or"]}</p>{birth(l, "b").split("<label class=\"chk\">")[0]}<div style="margin-top:10px"><button class="btn w" onclick="byB()">{d["ui"]["go"]}</button></div></section><div id="out"></div>'
    t = {'rel': d['rel'], 'P': {k: P[k] for k in ['relh', 'good', 'care', 'none', 'samjae', 'mnote', 'ry', 'h1']}, 'tiles': tiles(l, '2027')}
    js = r'''<script>
function byB(){var p=MG.parse(MG.$('b').value);if(!p){alert(T.ui.err);return;}show(MG.zodiac(p[0],p[1],p[2]));}
function show(a){var r=MG.brRel(a,7),g=[],c=[];MG.M27.forEach(function(m){var x=MG.brRel(a,m[2]);if(x==='liuhe'||x==='sanhe')g.push(m[0]);else if(x==='chung'||x==='wonjin')c.push(m[0]);});window._a=a;
 var f=function(l){return l.length?l.map(MI.mon).join(', '):T.P.none;};
 MG.$('out').innerHTML='<div class="card fade"><div class="big">'+MG.img('z'+a,'res-img')+'<small>'+T.P.relh+'</small><b>'+MI.EMO[a]+' '+T.ani[a]+' × 🐑 · '+T.rel[r]+'</b></div><p style="margin-top:12px">'+T.P.ry[r]+'</p>'
 +([3,7,11].indexOf(a)>=0?'<p class="note" style="background:#fff7e6;padding:10px 12px;border-radius:12px">'+T.P.samjae+'</p>':'')
 +'<h3>🍀 '+T.P.good+'</h3><p>'+f(g)+'</p><h3>🐢 '+T.P.care+'</h3><p>'+f(c)+'</p><p class="note">'+T.P.mnote+'</p>'
 +'<div class="row"><button class="btn share" style="flex:1" onclick="card()">'+T.ui.card+'</button><button class="btn ghost" style="flex:1" onclick="sh()">'+T.ui.link+'</button></div></div>'
 +MI.rsv('y2027')+'<section class="card"><h3>'+T.ui.more+'</h3>'+T.tiles+'</section>';
 MG.$('out').scrollIntoView({behavior:'smooth'});MI.ev('mi_2027',{a:a});}
function card(){var a=window._a,r=MG.brRel(a,7);MI.card({img:'/img/z'+a+'.webp',kicker:T.P.h1,title:MI.EMO[a]+' '+T.ani[a],sub:'2027 · '+T.rel[r],lines:[],path:location.pathname},T.P.h1+' '+T.ani[a],location.origin+location.pathname+'?from=share');}
function sh(){MI.share(T.P.h1,T.P.h1+' '+MI.EMO[window._a]+' '+T.ani[window._a],location.origin+location.pathname+'?from=share');}
</script>'''
    return ipage(l, '2027', body, js, t)


def pages():
    out = {}
    for l in LANGS:
        out[f'{l}/index.html'] = home(l)
        out[f'{l}/saju.html'] = saju(l)
        out[f'{l}/compatibility.html'] = compat(l)
        out[f'{l}/korean-name.html'] = kname(l)
        out[f'{l}/past-life.html'] = past(l)
        out[f'{l}/2027.html'] = y2027(l)
    return out
