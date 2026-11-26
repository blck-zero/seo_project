"""Offline SEO regression audit. Requires lxml; run from repository root."""
import json, re, sys
from pathlib import Path
from urllib.parse import urlparse, unquote
from lxml import html, etree
ROOT=Path(__file__).resolve().parents[1]
files=sorted(ROOT.glob('**/index.html'))
pages={('/' if p.parent==ROOT else '/'+str(p.parent.relative_to(ROOT))+'/'):html.fromstring(p.read_text()) for p in files}
errors=[]; rows=[]; titles=[]; descriptions=[]
for route,s in pages.items():
 def check(ok,message):
  if not ok: errors.append({'page':route,'issue':message})
 title=''.join(s.xpath('//title/text()')); desc=''.join(s.xpath('//meta[@name="description"]/@content'))
 titles.append(title); descriptions.append(desc)
 check(bool(title),'Missing title'); check(bool(desc),'Missing description'); check(len(s.xpath('//h1'))==1,'Expected one H1')
 canonical=s.xpath('//link[@rel="canonical"]/@href'); check(bool(canonical) and urlparse(canonical[0]).path==route,'Canonical path mismatch')
 for href in s.xpath('//a/@href'):
  u=urlparse(href)
  if u.scheme or u.netloc: continue
  target=u.path or route
  if not target.startswith('/'): target=route+target
  if target.endswith('index.html'): target=target[:-10]
  if target not in pages: check(False,'Broken internal link: '+href)
  elif u.fragment: check(bool(pages[target].xpath('//*[@id=$id]',id=unquote(u.fragment))),'Broken fragment: '+href)
 schemas=[]
 for j in s.xpath('//script[@type="application/ld+json"]/text()'):
  try: schemas.append(json.loads(j))
  except ValueError: check(False,'Invalid JSON-LD')
 main=s.xpath('//main')[0]; links=main.xpath('.//a/@href')
 rows.append({'url':route,'title':title,'words':len(re.findall(r"\b[\w’-]+\b",main.text_content())),'internal_links':sum(not urlparse(x).scheme for x in links),'outbound_links':sum(urlparse(x).scheme in ('http','https') for x in links),'schemas':[x.get('@type') for x in schemas]})
for label,values in [('title',titles),('description',descriptions)]:
 if len(set(values))!=len(values): errors.append({'page':'all','issue':'Duplicate '+label})
for filename in ['sitemap.xml','robots.txt']:
 if not (ROOT/filename).exists(): errors.append({'page':'site','issue':'Missing '+filename})
if (ROOT/'sitemap.xml').exists():
 locations=etree.parse(str(ROOT/'sitemap.xml')).xpath('//*[local-name()="loc"]/text()')
 if {urlparse(x).path for x in locations}!=set(pages): errors.append({'page':'site','issue':'Sitemap route mismatch'})
result={'pages':len(pages),'issues':len(errors),'errors':errors,'inventory':rows,'homepage_html_bytes':(ROOT/'index.html').stat().st_size,'css_bytes':(ROOT/'css/style.css').stat().st_size}
print(json.dumps(result,indent=2))
if '--strict' in sys.argv and errors: sys.exit(1)
