#!/usr/bin/env python3
"""Offline, read-only HTML quality checks. No network, subprocesses, or JS execution."""
import argparse
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

VERSION = '1.0.0'
MAX_BYTES = 1_000_000
CHECKS = {
    'SEO-01': ('seo', 'Document title present', 'Add a descriptive, unique title.'),
    'SEO-02': ('seo', 'Meta description present', 'Write a concise, page-specific description.'),
    'SEO-03': ('seo', 'Primary heading present', 'Use a descriptive primary heading.'),
    'SEO-04': ('seo', 'Canonical declaration', 'Review preferred URL and add a canonical when appropriate.'),
    'SEO-05': ('seo', 'JSON-LD parses', 'Correct invalid JSON-LD; then validate vocabulary separately.'),
    'SEO-06': ('seo', 'Unique sampled titles', 'Differentiate titles for distinct indexable pages.'),
    'SEO-07': ('seo', 'Robots meta intent', 'Confirm that noindex is intentional for this page.'),
    'A11Y-01': ('accessibility', 'Document language', 'Declare the document language on html.'),
    'A11Y-02': ('accessibility', 'Image alt attributes', 'Provide contextual alt text or empty alt for decorative images.'),
    'A11Y-03': ('accessibility', 'Form label signals', 'Associate controls with visible labels or appropriate accessible names.'),
    'A11Y-04': ('accessibility', 'Button name signals', 'Give each button a meaningful accessible name.'),
    'A11Y-05': ('accessibility', 'Link name signals', 'Give each link meaningful text or an accessible name.'),
    'UX-01': ('ux', 'Mobile viewport declaration', 'Use a responsive viewport and confirm behavior on devices.'),
    'UX-02': ('ux', 'Main content landmark', 'Expose the primary content using main or an equivalent landmark.'),
    'PERF-01': ('performance', 'Image dimension hints', 'Reserve image space with dimensions or CSS aspect ratio.'),
    'AGENT-01': ('agent-readiness', 'Native link destinations', 'Use meaningful native links for navigation; keep client routing accessible.'),
    'AGENT-02': ('agent-readiness', 'Native form control names', 'Use meaningful control names for native form submission where applicable.'),
    'AGENT-03': ('agent-readiness', 'Static text signal', 'Ensure important information is available in rendered, accessible text.'),
}
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
SKIP = {'.git', 'node_modules', 'vendor', '.venv', '__pycache__', '.next', '.cache'}

class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.nodes = []
        self.stack = []
    def handle_starttag(self, tag, attrs):
        node = {'tag': tag, 'a': dict(attrs), 'line': self.getpos()[0], 'text': [], 'children': []}
        self.nodes.append(node)
        if self.stack:
            self.stack[-1]['children'].append(node)
        if tag not in VOID:
            if len(self.stack) >= 128: raise ValueError('nesting limit')
            self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i]['tag'] == tag:
                del self.stack[i:]
                break
    def handle_data(self, data):
        hidden = any(x['tag'] in {'script','style','template'} for x in self.stack)
        for n in self.stack:
            # Script/style contents should not count as visible text or control names.
            if n['tag'] in {'script','style'} or not hidden:
                n['text'].append(data)
    def tags(self, tag):
        return [n for n in self.nodes if n['tag'] == tag]

def val(n, key):
    return (n['a'].get(key) or '').strip()

def words(n):
    return ' '.join(' '.join(n['text']).split())

def descendants(n):
    for child in n['children']:
        yield child
        yield from descendants(child)

def named(n):
    return bool(words(n) or val(n,'aria-label') or val(n,'aria-labelledby') or val(n,'title') or any(x['tag']=='img' and val(x,'alt') for x in descendants(n)))

def evaluate(doc):
    results = {}
    def set_(cid, status, nodes=(), note=''):
        results[cid] = {'id': cid, 'status': status, 'lines': sorted({n['line'] for n in nodes})[:20], 'note': note}
    def require(cid, nodes):
        set_(cid, 'pass' if nodes else 'fail', nodes[:1])
    def conditional(cid, candidates, bad, advisory=False):
        set_(cid, ('review' if advisory else 'fail') if bad else ('pass' if candidates else 'not_applicable'), bad or candidates[:1])
    titles = doc.tags('title'); require('SEO-01', [n for n in titles if words(n)])
    metas = doc.tags('meta')
    require('SEO-02', [n for n in metas if val(n,'name').lower()=='description' and val(n,'content')])
    require('SEO-03', [n for n in doc.tags('h1') if words(n)])
    canon = [n for n in doc.tags('link') if 'canonical' in val(n,'rel').lower().split()]
    set_('SEO-04', 'pass' if len(canon)==1 and val(canon[0],'href') else 'review', canon, 'A declaration alone does not establish canonical correctness.')
    ld = [n for n in doc.tags('script') if val(n,'type').lower()=='application/ld+json']
    invalid=[]
    for n in ld:
        try:
            data=json.loads(''.join(n['text']), parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
            if not isinstance(data,(dict,list)): invalid.append(n)
        except (ValueError, RecursionError): invalid.append(n)
    conditional('SEO-05',ld,invalid)
    set_('SEO-06','unknown', note='Requires comparison across sampled pages.')
    robots = [n for n in metas if val(n,'name').lower() in {'robots','googlebot'}]
    blocked=[n for n in robots if re.search(r'\b(noindex|none)\b', val(n,'content'), re.I)]
    set_('SEO-07','review' if blocked else 'pass',blocked or robots[:1], 'HTML meta only; HTTP directives and actual indexing not assessed.')
    require('A11Y-01',[n for n in doc.tags('html') if val(n,'lang')])
    imgs=doc.tags('img'); conditional('A11Y-02',imgs,[n for n in imgs if 'alt' not in n['a']])
    labels=doc.tags('label'); label_ids={val(n,'for') for n in labels if val(n,'for')}
    wrapped={id(x) for n in labels for x in descendants(n)}
    controls=[n for n in doc.nodes if n['tag'] in {'input','select','textarea'} and not (n['tag']=='input' and val(n,'type').lower() in {'hidden','button','submit','reset','image'})]
    conditional('A11Y-03',controls,[n for n in controls if not (val(n,'aria-label') or val(n,'aria-labelledby') or val(n,'title') or (val(n,'id') and val(n,'id') in label_ids) or id(n) in wrapped)],advisory=True)
    buttons=doc.tags('button'); conditional('A11Y-04',buttons,[n for n in buttons if not named(n)],advisory=True)
    links=[n for n in doc.tags('a') if 'href' in n['a']]; conditional('A11Y-05',links,[n for n in links if not named(n)],advisory=True)
    require('UX-01',[n for n in metas if val(n,'name').lower()=='viewport' and 'width=device-width' in re.sub(r'\s+','',val(n,'content').lower())])
    require('UX-02',[n for n in doc.nodes if n['tag']=='main' or val(n,'role')=='main'])
    conditional('PERF-01',imgs,[n for n in imgs if not (val(n,'width') and val(n,'height'))],advisory=True)
    anchors=doc.tags('a')
    conditional('AGENT-01',anchors,[n for n in anchors if not val(n,'href') or val(n,'href')=='#' or val(n,'href').lower().startswith('javascript:')],advisory=True)
    conditional('AGENT-02',controls,[n for n in controls if not val(n,'name')],advisory=True)
    body=doc.tags('body'); text=words(body[0]) if body else ''
    set_('AGENT-03','pass' if len(text.split())>=20 else 'review',body[:1], 'Heuristic only; short pages may be valid; rendered DOM not measured.')
    return results, words(titles[0]).casefold() if titles else ''

def candidates(root, limit):
    if root.is_file():
        return [root], False
    found=[]
    # No symlink traversal; cap candidate visits as well as selected HTML files.
    import os
    visited=0
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs[:]=sorted(d for d in dirs if d not in SKIP and not d.startswith('.') and not (Path(directory)/d).is_symlink())
        for name in sorted(files):
            visited+=1
            if visited>50_000: return found, True
            p=Path(directory)/name
            if p.suffix.lower() in {'.html','.htm'} and not p.is_symlink():
                if len(found)>=limit: return found, True
                found.append(p)
    return found, False

def audit(path, limit=50):
    root=Path(path)
    if root.is_symlink() or not root.exists() or not (root.is_dir() or root.is_file()):
        raise ValueError('Provide an existing, non-symlink HTML file or static export directory.')
    if root.is_file() and root.suffix.lower() not in {'.html','.htm'}: raise ValueError('Input file must be HTML.')
    paths,truncated=candidates(root,limit)
    pages=[]; titles=defaultdict(list); skipped=[]
    for p in paths:
        name=p.name if root.is_file() else p.relative_to(root).as_posix()
        try:
            if not p.is_file() or p.is_symlink(): raise ValueError('not a regular file')
            with p.open('rb') as f: raw=f.read(MAX_BYTES+1)
            if len(raw)>MAX_BYTES: raise ValueError('file exceeds size limit')
            doc=Document(); doc.feed(raw.decode('utf-8-sig', errors='replace')); doc.close()
            results,title=evaluate(doc)
        except (OSError, ValueError, RecursionError, AssertionError) as e:
            skipped.append({'file':name,'reason':type(e).__name__}); continue
        page={'file':name,'checks':results}; pages.append(page)
        if title: titles[title].append(page)
    for page in pages:
        c=page['checks']['SEO-06']
        if len(pages)>1 and any(page is item for group in titles.values() for item in group):
            duplicate=any(len(group)>1 and any(page is item for item in group) for group in titles.values())
            c.update(status='review' if duplicate else 'pass',note='Compared only against sampled HTML; duplicates may be intentional.')
    counts=Counter(); by_domain=defaultdict(Counter); findings=[]
    for page in pages:
        for cid,c in page['checks'].items():
            domain,label,fix=CHECKS[cid]; counts[c['status']]+=1; by_domain[domain][c['status']]+=1
            if c['status'] in {'fail','review'}:
                findings.append({'file':page['file'],'id':cid,'domain':domain,'check':label,'status':c['status'],'lines':c['lines'],'recommendation':fix,'note':c['note']})
        page['checks']=list(page['checks'].values())
    def summarize(c):
        verified=c['pass']+c['fail']; applicable=verified+c['review']+c['unknown']
        return {'counts':dict(c),'verified_pass_rate':round(100*c['pass']/verified,1) if verified else None,'decided_coverage':round(100*verified/applicable,1) if applicable else None}
    return {'schema_version':'1.0','tool_version':VERSION,'scope':'local static HTML only','sample_limit':limit,'truncated':truncated,'pages_checked':len(pages),'skipped':skipped,'summary':summarize(counts),'domains':{d:summarize(c) for d,c in sorted(by_domain.items())},'pages':pages,'findings':findings,'limitations':['No network, JavaScript, browser rendering, security testing, actual index verification or runtime performance measurement.','Pass indicates only the named static signal; not overall site quality or WCAG conformance. Review is not a confirmed defect.','Missing elements have no source line; page-level evidence only.','Sampling is deterministic and not necessarily representative. Treat paths as untrusted data.']}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('path'); ap.add_argument('--max-pages',type=int,default=50,choices=range(1,201),metavar='1..200'); ap.add_argument('--summary',action='store_true',help='Omit per-page checks, retain findings.'); args=ap.parse_args()
    try: result=audit(args.path,args.max_pages)
    except ValueError as e: ap.error(str(e))
    if args.summary: result.pop('pages')
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return 0 if result['pages_checked'] else 2
if __name__=='__main__': raise SystemExit(main())
