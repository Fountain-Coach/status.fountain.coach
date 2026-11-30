#!/usr/bin/env python3
"""Render the institutional narrative from the existing public architecture JSON.

The reviewed HTML shells remain source-owned; no network or private data.
The off-reel references page is deliberately not rewritten. --check is read-only.
"""
from pathlib import Path
import argparse, html, json, re

ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'site'
HOST='https://status.fountain.coach'; OWNER='https://github.com/Fountain-Coach/status.fountain.coach'
A=json.loads((SITE/'business-architecture.json').read_text()); B=json.loads((SITE/'for-agents/bootstrap.json').read_text())
I=A['institution']; N={x['id']:x for x in A['narrative']}; C={x['id']:x for x in A['semanticComponents']}; P={x['id']:x for x in A['products']}
E={x['id']:x for x in A['evidenceLedger']}; REVIEW=A['lastReviewed']
def esc(s): return html.escape(str(s),quote=True)
def en(x): return esc(x['en'] if isinstance(x,dict) else x)
def link(url,label): return f'<a href="{esc(url)}">{esc(label)}</a>'
def para(text,css=''): return '<p'+(f' class="{css}"' if css else '')+'>'+text+'</p>'
def title(text,level=2,id=None): return f'<h{level}'+(f' id="{esc(id)}"' if id else '')+'>'+esc(text)+f'</h{level}>'
def section(name,body,id=None): return '<section>'+title(name,id=id)+body+'</section>'
def claim_link(id): return link('/evidence/#'+id,'Evidence and boundary')
def story(id,more=True):
 n=N[id]; return section(n['title']['en'],para(en(n['text']))+(para(link(n['url'],'Read further')) if more else ''),id=id)
def wrap(h,body):return '<article>'+title(h,1)+body+'</article>'
def ledger_link(x):return link('/evidence/#'+x['id'],'Claim record')
def assessment(x):
 a=x.get('assessment',{}); return '<dl class="semantic-assessment"><dt>Development</dt><dd>'+esc(x['state'])+'</dd><dt>Operational acceptance</dt><dd>'+esc(a.get('operationalAcceptance','not asserted here').replace('-',' '))+'</dd><dt>Commercial availability</dt><dd>'+esc(a.get('commercialAvailability',x.get('commercialStatus','not asserted')).replace('-',' '))+'</dd></dl>'
def product(x):
 return '<section id="'+esc(x['id'])+'">'+title(x['label']['en'])+para(en(x.get('role',x['label'])))+assessment(x)+para(link(x['authority'],'Owning public reference'))+'</section>'
def claims():
 return ''.join('<section id="'+esc(x['id'])+'">'+title(x['claim']['en'])+para('Status: <strong>'+esc(x['lifecycle'])+'</strong> · reviewed <time datetime="'+esc(x['asOf'])+'">'+esc(x['asOf'])+'</time>','architecture-note')+para(en(x['boundary']))+'<ul>'+''.join('<li>'+link(u,u)+'</li>' for u in x['sources'])+'</ul></section>' for x in A['evidenceLedger'])
def cards(key):
 out=[]
 for x in A[key]:
  desc=x.get('description') or x.get('role') or x.get('note') or x.get('claimBoundary')
  out.append('<div class="architecture-card" id="'+esc(x['id'])+'"><strong>'+en(x['label'])+'</strong><span class="state-label">'+esc(x['state'])+'</span>'+(para(en(desc)) if desc else '')+'</div>')
 return '<div class="architecture-grid">'+''.join(out)+'</div>'
entities={I['id']:I}
for k in ('capabilities','assets','products','markets','businessModelPortfolio','semanticComponents','strategicHypotheses'):
 entities.update({x['id']:x for x in A[k]})

def entity_label(id):return en(entities[id]['label'])
def graph():
 # Readable, grouped relation list uses the exact machine predicates and IDs.
 groups={}
 for r in A['relationships']:groups.setdefault(r['source'],[]).append(r)
 return ''.join(title(entities[id]['label']['en'],3)+'<ul class="semantic-relations">'+''.join('<li>'+esc(r['predicate'].replace('-',' '))+' <strong>'+entity_label(r['target'])+'</strong> · '+claim_link(r['claim'])+'</li>' for r in rs)+'</ul>' for id,rs in groups.items())

purpose=en(I['purpose']); position=en(I['position'])
BODIES={
 '':wrap(I['position']['en'],para(en(I['description']),'feature-lead')+para(purpose)+''.join(story(x['id']) for x in A['narrative'])+section('What can be established today',para('Reframe provides the formative reference; the MIDI 2.0 implementation and the publication estate are visible public assets. FCIS and FCIS Press remain under development. The proposed economic model and delivery targets are not current commercial guarantees.')+para(link('/evidence/','Read the dated claim register')+' · '+link('/business-architecture/','Read the connected architecture')))+section('One institution, two ways to read',para('This narrative and the machine-readable model describe the same public institutional knowledge. Public facts, proposals and private execution authorities remain distinct.')+para(link('/for-agents/','For agents and machine readers')+' · '+link('/business-architecture.json','Architecture JSON')+' · '+link('/transparency/','Transparency and legal context')))),
 'company':wrap('The company behind the work.',para(en(I['description']),'feature-lead')+para('Founded and led by Benedikt Eickhoff in Berlin, Fountain Coach develops software and reusable infrastructure. The institutional purpose is '+purpose[0].lower()+purpose[1:])+story('origin')+story('discovery')+section('Ownership boundary',para('Reframe is a distinct product, not the company as a whole. Public repositories are a verifiable selection, not a complete inventory of proprietary code, internal tools, integrations, methods or product knowledge. Private implementation and protected business information remain outside this projection.')+para(link('/transparency/','Transparency')))),
 'reframe':wrap(N['origin']['title']['en'],para(en(N['origin']['text']),'feature-lead')+para('Reframe is an AI-assisted working environment for authors working with long and complex manuscripts. It is not only a text generator: it supports structured, longer-term work around existing material.')+section('From a product to a reusable foundation',para(en(N['discovery']['text']))+para(link('https://book.fountain.coach/','Book of Reframe')+' · '+link('/foundation/','Technical foundation')+' · '+claim_link('evidence-reframe-reference')))+section('Claim boundary',assessment(P['reframe'])+para('This page does not assert commercial success, revenue, customer numbers or runtime completeness.'))),
 'foundation':wrap('A reusable foundation for accountable work.',para(en(N['discovery']['text']),'feature-lead')+section('The owned architecture',para('Reusable native components, the FCIS-KIT development discipline, data and rendering systems, accessibility and governance infrastructure grew through work on Reframe. FCIS specifies a Go operating environment while retaining source-owned domain implementations where applicable.')+para(link(P['fcis-operating-environment']['authority'],'Public FCIS architecture contract')+' · '+claim_link('evidence-fcis-contract')))+section('How the parts relate', '<dl class="semantic-components">'+''.join('<dt id="'+esc(x['id'])+'">'+en(x['label'])+'</dt><dd>'+en(x['description'])+' <span class="state-label">'+esc(x['state'])+'</span></dd>' for x in A['semanticComponents'] if x['kind'] in ('governed-component','voice-role'))+'</dl>')+section('Open infrastructure',para('MIDI 2.0 is a communication and discovery foundation, not a proprietary standard. Fountain Coach maintains software and machine-readable representations; the MIDI Association remains normative authority.')+para(link('/midi2/','MIDI 2.0 implementation context')+' · '+link('/business-architecture/','Business architecture')))+para('These are architectural roles, not an inventory of admitted runtime operations. Public repositories document a verifiable selection.')),
 'product-fields':wrap('From creative work to economic action.',para(en(I['position']),'feature-lead')+product(P['reframe'])+product(P['fcis-operating-environment'])+'<section id="fcis-press">'+title('FCIS Press')+para(en(N['realization']['text']))+title('The intended journey',3)+'<ol><li>Compose a letter or book with editorial and typesetting assistance (Setzerin).</li><li>Inspect a readable proof and select a suitable production and delivery option.</li><li>The human owner explicitly approves the intended operation and provider cost.</li><li>An admitted external service instrument performs the authorized operation.</li><li>The Witness reports the observed outcome; FountainStore retains the evidence.</li></ol>'+assessment(P['fcis-press'])+para(claim_link('evidence-press-intent')+' · '+claim_link('evidence-rapid-delivery'))+'</section>'+section('Other product fields',para('The earlier creative fields remain relevant: music and audio, interactive tools, local AI, stage and media, developer tools and B2B integrations. Domain administration and other external digital services are possible subsequent instrument domains. None is claimed as a new available product here.')+para(link('/business-model/','Economic model')))),
 'business-model':wrap('Software, not the ownership of every service.',para(en(N['horizon']['text']),'feature-lead')+section('The first commercial hypothesis',para(en(N['realization']['text']))+para('The defining measure is elapsed time from owner approval to physical receipt. Compare cutoffs, production capacity, collection, dispatch, delivery and price; measure observed receipt separately from an estimate.')+para(claim_link('evidence-rapid-delivery')))+section('Where economic value could form',para('Fountain Coach would earn through software licensing, maintenance, specialized instruments and Skills. Customers would own their provider relationships and pay providers directly. Fountain Coach would not finance customer transactions or resell the underlying postage, printing, hosting or model usage in this proposed model.')+para(claim_link('evidence-independent-business')))+section('The wider portfolio',para('Reframe product economics, FCIS-KIT developer tools, open MIDI infrastructure and a possible instrument ecosystem remain distinct economic questions. The machine-readable portfolio retains their individual models.')+cards('businessModelPortfolio'))+section('Next validation',para(en(A['strategicHypotheses'][-2]['nextValidation']))+para(en(A['strategicHypotheses'][-1]['nextValidation']))+para('These are strategic projections, not claims of revenue, customers or commercial availability.'))),
 'business-architecture':wrap('An architecture of relationships.',para(en(I['position']),'feature-lead')+para('Capabilities, assets, products, markets and evidence are distinct, but their relationships explain the institution. The same stable entity and claim identities appear in the machine-readable architecture.')+section('Developmental relationships',graph())+section('Capabilities',cards('capabilities'))+section('Assets',cards('assets'))+section('Products',cards('products'))+section('Markets',cards('markets'))+section('Evidence and states',para('Development maturity, operational acceptance and commercial availability are separate assessments. Each new relationship names a dated public claim. The public projection never confers runtime authority.')+para(link('/evidence/','Evidence ledger')+' · '+link('/business-architecture.json','Complete JSON')+' · '+link('/business-architecture.schema.json','Schema')+' · '+link('/for-agents/','Machine entry')))),
 'evidence':wrap('Claims must point to evidence.',para('This is the dated public claim register, rendered from the same machine-readable evidence ledger. A source link identifies documentary support; it does not prove a live runtime or a commercial transaction.')+claims()+para('The evidence lifecycle is proposed → implemented → demonstrated → evidenced → externally verified. Private source, credentials, internal Store data and unpublished evidence remain protected. '+link('/business-architecture.json','Machine-readable claim ledger'))),
 'for-agents':wrap('The same institution, read by a machine.',para('The canonical JSON router identifies the source owners and their boundaries. The business architecture supplies the connected public knowledge, including the same developmental narrative, typed relationships, dated claims and separate assessment axes.')+para(link('/for-agents/bootstrap.json','Canonical bootstrap JSON')+' · '+link('/.well-known/agent-bootstrap.json','Equivalent discovery JSON')+' · '+link('/llms.txt','Text discovery'))+section('Read in this order','<ol><li>'+link('/company/','Company identity and purpose')+'</li><li>'+link('/business-architecture.json','Institution, narrative, entities, relationships and assessment axes')+'</li><li>'+link('/business-architecture.schema.json','Schema')+'</li><li>'+link('/evidence/','Dated claims and their boundaries')+'</li><li>'+link(P['fcis-operating-environment']['authority'],'Public FCIS design authority')+'; consult the actual admitted runtime only where authorized.</li></ol>')+section('Semantic parity',para('Follow each relationship by its stable source and target ID and its claim ID. Do not infer runtime availability, commercial availability or new permission from a public record. When the necessary authority is inaccessible, report that boundary. Ordinary public reading does not require private access.')+para('Edition reviewed <time datetime="'+REVIEW+'">'+REVIEW+'</time>. '+link('/','Human narrative')))),
}
# Render within the existing page shells; retain every original route and footer.
ROUTES=[('', 'Overview'),('company','Company'),('reframe','Reframe'),('foundation','Foundation'),('product-fields','Products & services'),('business-model','Business model'),('business-architecture','Architecture'),('evidence','Evidence'),('midi2','MIDI 2.0'),('for-agents','For agents'),('transparency','Transparency')]
ORG={'@type':'Organization','@id':'https://fountain.coach/#organization','name':'Fountain Coach','url':'https://fountain.coach/','logo':HOST+'/assets/fountain-coach-logo-transparent.png'}

def render(f):
 path='' if f.parent==SITE else f.parent.name
 original=f.read_text(); t=original
 if path=='references':return t # explicitly off-reel, plain, recipient-focused
 if path in BODIES:
  t=re.sub(r'(<main\b[^>]*>.*?</nav>).*?(</main>)',lambda m:m[1]+'<p class="eyebrow">FOUNTAIN COACH · PUBLIC INSTITUTIONAL RECORD</p>'+BODIES[path]+m[2],t,count=1,flags=re.S)
 h=re.search(r'<h1>(.*?)</h1>',t,re.S); assert h,(f,'missing h1')
 heading=html.unescape(re.sub('<[^>]+>','',h[1])); url=HOST+('/'+path+'/' if path else '/')
 descriptions={'':I['description']['en'],'company':I['purpose']['en'],'reframe':N['origin']['text']['en'],'foundation':N['discovery']['text']['en'],'product-fields':N['realization']['text']['en'],'business-model':N['horizon']['text']['en'],'business-architecture':'Connected capabilities, assets, products, markets, dated claims and evidence boundaries.','evidence':'Dated public claims and their supporting authorities, with explicit limitations.','for-agents':'Machine-readable institutional knowledge, typed relations, claims and authority routing.'}
 old_desc=re.search(r'<meta name="description" content="([^"]*)">',t); desc=descriptions.get(path,html.unescape(old_desc[1]) if old_desc else heading)
 # Normalise metadata deterministically, including legacy OG image attributes.
 t=re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>\s*','',t,flags=re.S)
 t=re.sub(r'<meta (?:name|property)="(?:og:[^"]+|twitter:[^"]+|description|fountain:semantic-revision)"[^>]*>\s*','',t)
 t=re.sub(r'<link rel="alternate" type="application/json"[^>]*>\s*','',t)
 t=re.sub(r'<link rel="canonical"[^>]*>','',t)
 t=re.sub(r'<title>.*?</title>','<title>'+esc(heading+' · Fountain Coach')+'</title>',t,flags=re.S)
 metadata=[('name','description',desc),('name','fountain:semantic-revision',A['semanticRevision']),('property','og:type','website'),('property','og:site_name','Fountain Coach'),('property','og:title',heading),('property','og:description',desc),('property','og:url',url),('property','og:image',HOST+'/assets/status-screenplay-plate.svg'),('property','og:image:alt','Documentary diagram connecting context, object and evidence'),('property','og:image:width','1200'),('property','og:image:height','630'),('name','twitter:card','summary_large_image'),('name','twitter:title',heading),('name','twitter:description',desc),('name','twitter:image',HOST+'/assets/status-screenplay-plate.svg'),('name','twitter:image:alt','Documentary diagram connecting context, object and evidence')]
 page={'@type':'WebPage','@id':url+'#webpage','url':url,'name':heading,'description':desc,'inLanguage':'en','dateModified':REVIEW,'publisher':{'@id':ORG['@id']},'about':{'@id':ORG['@id']},'isPartOf':{'@id':HOST+'/#website'}}
 ld={'@context':'https://schema.org','@graph':[ORG,{'@type':'WebSite','@id':HOST+'/#website','url':HOST+'/','name':'Fountain Coach — Status','publisher':{'@id':ORG['@id']}},page]}
 meta=''.join(f'<meta {k}="{n}" content="{esc(v)}">' for k,n,v in metadata)+f'<link rel="canonical" href="{url}"><link rel="alternate" type="application/json" href="/business-architecture.json" title="Institutional architecture"><link rel="alternate" type="application/json" href="/for-agents/bootstrap.json" title="Agent bootstrap">'+'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')+'</script>'
 t=t.replace('</head>',meta+'\n</head>',1)
 nav=''.join(f'<a'+(' class="active" aria-current="page"' if k==path else '')+f' href="/{k+"/" if k else ""}">{esc(label)}</a>' for k,label in ROUTES)
 t=re.sub(r'(<nav id="site-nav"[^>]*>).*?</nav>',lambda m:m[1]+nav+'</nav>',t,count=1,flags=re.S)
 t=t.replace('<a href="/">Fountain Coach</a>','<a href="https://fountain.coach/">Fountain Coach</a>')
 t=re.sub(r'<div class="header-actions semantic-controls">.*?</div>','',t,count=1,flags=re.S)
 t=t.replace('</header>','<div class="header-actions semantic-controls"><button class="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false">Index</button><button class="theme-toggle" type="button" aria-label="Change colour theme">Theme: system</button></div></header>',1)
 return t

def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
 for f in sorted(SITE.rglob('index.html')):
  content=render(f)
  if args.check:assert content==f.read_text(),f'Projection drift: {f}'
  else:f.write_text(content)
 print('STATUS_SEMANTIC_PROJECTION_'+('VERIFIED' if args.check else 'RENDERED'))
if __name__=='__main__':main()
