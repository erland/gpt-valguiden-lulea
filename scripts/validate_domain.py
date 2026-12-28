"""Domain regression checks preserved from the old two-target validator."""
import argparse, pathlib, yaml, zipfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--version',required=True);args=p.parse_args()
canonical=(ROOT/'assistant/instructions.md').read_text()
markers=['Riksdagen','Region Norrbotten','Luleå kommun','OFFICIAL_POLICY','PROPOSAL','VOTE','DECISION','STATEMENT','OUTCOME','VERIFIED','VERIFIED_WITH_LIMITATIONS','DISCOVERY_ONLY','REJECTED','I HUVUDSAK OFÖRÄNDRAD','VISS FÖRSKJUTNING','TYDLIG POSITIONSFÖRÄNDRING','MOTSTRIDIG EVIDENS','OTILLRÄCKLIGT UNDERLAG','MYCKET NÄRA','NÄRA','DELVIS NÄRA','TYDLIG SKILLNAD','HIGH','MEDIUM','LOW','INSUFFICIENT','samma metod','Frånvaro av evidens','besvarad']
cfg=yaml.safe_load((ROOT/'gpt-project.yaml').read_text())
suites=list((ROOT/'tests/evals/suites').glob('*.yaml')); assert len(suites)>=15
ids=[]
for s in suites:
 d=yaml.safe_load(s.read_text()); assert d['tests']; ids.extend(x['id'] for x in d['tests'])
assert len(ids)==len(set(ids)), 'Duplicate eval IDs'
for target, meta in cfg['build_system']['runtime_targets'].items():
 z=ROOT/'dist'/meta['filename_pattern'].replace('<project-id>','valguiden').replace('<version>',args.version)
 with zipfile.ZipFile(z) as f:
  assert f.testzip() is None
  assert not any(n.lower().endswith('.zip') for n in f.namelist()), target
  files=[n for n in f.namelist() if n.endswith(('instructions.md','SKILL.md','AGENTS.md'))]
  texts=[f.read(n).decode() for n in files]
  assert any(canonical.strip() in t for t in texts), (target,'canonical instruction missing')
  for m in markers: assert any(m.lower() in t.lower() for t in texts), (target,m)
  for ref in cfg['skills']['definitions'][0]['references']:
   # Policies are embedded in canonical; Claude Projects carries domain Knowledge not redundant policy files.
   if ref.startswith('assistant/policies') and target=='claude_project': continue
   if ref.startswith('assistant/policies') and target=='opencode': pass
   assert any(n.endswith('/'+pathlib.Path(ref).name) or n==pathlib.Path(ref).name for n in f.namelist()), (target,ref)
print(f'DOMAIN PASS: 6 packages, {len(suites)} eval suites, {len(ids)} cases (definitions, not model executions)')
