#!/usr/bin/env python3
"""Compute the rubric score from a completed local report; does not verify evidence."""
import argparse
import json
from pathlib import Path

WEIGHTS = {'UX':14,'UI':10,'AX':12,'SEO':12,'PF':12,'CV':10,'AR':10,'MT':8,'DA':8,'LT':4}
VALUES = {'pass':1,'partial':.5,'fail':0}
EXPECTED = {f'{p}-{i:02}' for p in WEIGHTS for i in range(1,5)}

def score(report):
    criteria=report['criteria']
    if report.get('rubric_version')!='1.0': raise ValueError('Unsupported rubric version')
    if not isinstance(report.get('primary_journey_observed'),bool): raise ValueError('primary_journey_observed must be boolean')
    if len(criteria)!=40 or {c['id'] for c in criteria}!=EXPECTED: raise ValueError('Exactly one of each of the 40 criterion IDs is required')
    for c in criteria:
        if c['state'] not in {*VALUES,'unknown','not_applicable'} or not isinstance(c['evidence'],str) or not c['evidence'].strip(): raise ValueError('Invalid criterion state or missing evidence/reason')
    def calc(rows):
        a=v=e=0
        for c in rows:
            w=WEIGHTS[c['id'].split('-')[0]]/4
            if c['state']!='not_applicable': a+=w
            if c['state'] in VALUES: v+=w; e+=w*VALUES[c['state']]
        return {'quality':round(100*e/v,2) if v else None,'coverage':round(100*v/a,2) if a else None,'applicable_weight':a,'verified_weight':v}
    overall=calc(criteria)
    raw_coverage=100*overall['verified_weight']/overall['applicable_weight'] if overall['applicable_weight'] else 0
    withheld=raw_coverage<70 or not report['primary_journey_observed']
    if withheld: overall['quality']=None
    return {'rubric_version':'1.0','overall':overall,'quality_withheld':withheld,'pillars':{p:calc([c for c in criteria if c['id'].startswith(p+'-')]) for p in WEIGHTS},'warning':'Scores are heuristic and depend on the supplied evidence judgments; this tool cannot verify them.'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('report');args=ap.parse_args()
    try:
        with Path(args.report).open('rb') as f: raw=f.read(2_000_001)
        if len(raw)>2_000_000: raise ValueError('Report too large')
        result=score(json.loads(raw))
    except (ValueError,KeyError,TypeError,OSError) as e: ap.error(str(e))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
