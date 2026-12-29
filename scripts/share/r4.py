import re
S='''<style id="r4">
main .tool-box,.tool-box{border-radius:24px;border-color:#dfe5f0;padding:26px 28px;}
.tool-input{border-radius:14px;border-color:rgba(19,27,54,.18);background:#fff;}
.tab-btn{border-radius:14px;min-height:48px;}
.result-card,.sev-main{background:none;color:var(--ink,#131b36);padding:0;border-radius:0;margin:22px 0 14px;}
.result-card__sub,.sev-main__label{color:#4b5571;opacity:1;font-size:.95rem;font-weight:500;}
.result-card__big,.sev-main__val{font-size:2.4rem;font-weight:700;letter-spacing:-.04em;line-height:1.25;color:var(--pt,#2f54d8);font-variant-numeric:tabular-nums;}
.result-row,.sev-sub__item{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid #e3e8f2;font-size:1rem;}
.result-row span:first-child,.sev-sub__item span{color:#4b5571;}.result-row span:last-child{font-variant-numeric:tabular-nums;}
.sev-tbl,.sev-table{width:100%;border-collapse:collapse;margin-bottom:14px;font-size:1rem;}
.sev-tbl td,.sev-table td{padding:11px 0;border-bottom:1px solid #e3e8f2;color:var(--ink,#131b36);font-weight:500;text-align:right;font-variant-numeric:tabular-nums;}
.sev-tbl td:first-child,.sev-table td:first-child{color:#4b5571;width:42%;text-align:left;font-weight:400;}
.sev-next,.nx{background:#eef2fc!important;border-color:#d5def5!important;}
@media (max-width:600px){main .tool-box,.tool-box{padding:20px 18px;}.result-card__big,.sev-main__val{font-size:2.1rem;}}
</style>'''
for f in 'salary severance unemployment-benefit weekly-holiday-pay'.split():
    p=f'tools/{f}.html';s=open(p).read();s=re.sub(r'<style id="r4">.*?</style>\n?','',s,flags=re.S)
    s=s.replace('</head>',S+'\n</head>',1);open(p,'w').write(s)
