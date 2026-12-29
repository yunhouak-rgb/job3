import re,os
IN={'incident-report':('시말서|경위서',['incident-report-guide']),
'handover':('인수인계',['resignation-notice-guide','working-while-job-searching','resignation-letter-guide','recommended-resignation-guide','after-final-offer-guide']),
'cover-letter-form':('자기소개서 양식|자소서 양식|자유양식',['physical-therapist-cover-letter','dental-hygienist-cover-letter']),
'labor-contract':('근로계약서',['inclusive-wage-system-2026','resignation-notice-guide','separation-certificate-guide','career-certificate-guide','weekly-holiday-pay-conditions']),
'payslip':('급여명세서',['inclusive-wage-system-2026','ordinary-wage-vs-average-wage','minimum-wage-2027','weekly-holiday-pay-conditions','wage-arrears-report-guide','salary-net-table-2026']),
'freelancer-tax':(r'3\.3%',['minimum-wage-2027','income-amount-certificate'])}
LI={'jpg-to-pdf':('사진을 PDF로 바꾸기',['pdf-size-reduce','pdf-page-delete-split','social-insurance-certificate','health-insurance-qualification-certificate','resume-writing-guide']),
'pdf-to-jpg':('PDF를 사진으로 바꾸기',['pdf-size-reduce','pdf-page-delete-split','withholding-tax-receipt','income-amount-certificate']),
'pdf-compress':('PDF 용량 줄이기',['pdf-page-delete-split','resume-writing-guide','health-insurance-qualification-certificate']),
'cover-letter-form':('자기소개서 양식',['cover-letter-motivation-examples','cover-letter-growth-process-guide','cover-letter-length']),
'freelancer-tax':('3.3% 계산기',['withholding-tax-receipt','year-end-tax-2026']),
'annual-leave':('연차 계산기',['public-holidays-2027','annual-leave-promotion-worker'])}
for t,(k,ps) in IN.items():
    for p in ps:
        f=f'blog/{p}.html';s=open(f,encoding='utf-8').read();a=s.find('<main');b=s.find('</main>')
        for m in re.finditer(r'<(p|li)>(.*?)</\1>',s[a:b],re.S):
            x=m.group(2)
            if '<a ' in x: continue
            q=re.search(k,x)
            if not q: continue
            y=x[:q.start()]+f'<a href="/tools/{t}">{q.group(0)}</a>'+x[q.end():]
            st=a+m.start(2);s=s[:st]+y+s[st+len(x):];open(f,'w',encoding='utf-8').write(s)
            print(t,p,'|',re.sub('<[^>]+>','',x)[max(0,q.start()-25):q.end()+25]);break
        else: print('못 넣음',t,p)
for t,(n,ps) in LI.items():
    for p in ps:
        f=f'blog/{p}.html'
        if not os.path.exists(f): print('없음',p);continue
        s=open(f,encoding='utf-8').read();h=f'/tools/{t}"';i=s.find('<section class="next">');e=s.find('</section>',i)
        if i<0: print('목록없음',p);continue
        if h in s[i:e]: print('이미',t,p);continue
        j=s.find('<ul>',i)+4;s=s[:j]+f'<li><a href="/tools/{t}">{n}</a></li>'+s[j:];open(f,'w',encoding='utf-8').write(s);print('목록',t,p)
