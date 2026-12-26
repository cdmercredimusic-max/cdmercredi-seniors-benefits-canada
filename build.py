import json, pathlib
base='https://www.canada.ca/en/'
p=base+'services/benefits/publicpensions/'
d=base+'services/benefits/disability/canada-disability-benefit'
a='https://www.alberta.ca/'
t=base+'revenue-agency/services/tax/individuals/'
sources={
'cpp':p+'cpp.html','ce':p+'cpp/eligibility.html','ca':p+'cpp/amount.html','ct':p+'cpp/when-start.html','cr':p+'cpp/child-rearing.html','cp':p+'cpp/payment-amounts.html','sur':p+'cpp/cpp-survivor-pension.html','cd':p+'cpp-disability-benefit.html',
'oe':p+'old-age-security/eligibility.html','op':p+'old-age-security/payments.html','ot':p+'old-age-security/when-start.html','oa':p+'old-age-security/apply.html','est':'https://estimateursv-oasestimator.digital.service.canada.ca/','as':p+'old-age-security/guaranteed-income-supplement/allowance-survivor.html',
'cbe':d+'/eligibility.html','cba':d+'/amount.html','cbap':d+'/apply.html','cbp':d+'/payments.html','dtc':t+'segments/tax-credits-deductions-persons-disabilities/disability-tax-credit/about-dtc.html','rdsp':t+'topics/registered-disability-savings-plan-rdsp.html','cg':base+'revenue-agency/services/child-family-benefits/canada-groceries-essentials-benefit.html','care':t+'topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/canada-caregiver-amount.html','slips':t+'topics/about-your-tax-return/tax-return/completing-a-tax-return/tax-slips.html','de':base+'services/benefits/dental/dental-care-plan/qualify.html','da':base+'services/benefits/dental/dental-care-plan/apply.html','dr':base+'services/benefits/dental/dental-care-plan/member-eligibility-review.html','ab':a+'alberta-seniors-benefit','abdent':a+'dental-optical-assistance-seniors','abhealth':a+'seniors-health-benefits','abneeds':a+'seniors-special-needs-assistance','abapply':a+'seniors-financial-assistance','abfin':a+'financial-assistance-for-seniors','aish':a+'aish-eligibility','finder':base+'services/benefits/finder.html','pay':base+'services/benefits/calendar.html'}
articles=[]
for line in pathlib.Path('articles.txt').read_text().splitlines():
 if line.startswith('@'): category=line[1:];continue
 k,title,body=line.split('|')
 articles.append(dict(category=category,title=title,body=body,url=sources[k]))
assert len(articles)==100 and len({x['title'] for x in articles})==100
pathlib.Path('articles.js').write_text('const articles = '+json.dumps(articles,ensure_ascii=False)+';\n')
pathlib.Path('sources.json').write_text(json.dumps(sorted(set(sources.values())),indent=2))
