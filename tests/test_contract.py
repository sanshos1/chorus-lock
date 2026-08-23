import ast,pathlib
P=pathlib.Path(__file__).parents[1]/'contracts'/'contract.py';S=P.read_text(encoding='utf-8')
def gate():
 n=next(x for x in ast.parse(S).body if isinstance(x,ast.FunctionDef) and x.name=='chorus_gate');z={};exec(compile(ast.Module([n],[]),str(P),'exec'),z);return z['chorus_gate']
def test_surface():ast.parse(S);assert all(x in S for x in ('convene','lock_refrain','get_chorus','run_nondet_unsafe'))
def test_silence_when_sources_fail():assert gate()('LOCKED',3,3,0,4)=='SILENT'
def test_threshold_uses_authenticated_alignment():assert gate()('LOCKED',3,3,3,4)=='LOCKED'
def test_disagreement_stays_polyphonic():assert gate()('LOCKED',2,3,4,4)=='POLYPHONIC'
def test_no_caller_indexes_choose_result():assert 'aligned_voice_indexes' not in S and 'Fetched record:' in S
def test_each_voice_has_independent_verdict():assert '_voice_verdict' in S and "'ALIGNED' if value=='ALIGNED' else 'DISSENT'" in S
def test_valid_initializer():assert 'def __init__(self):pass' in S
def test_frontend_uses_contract_fields():
 ui=(P.parents[1]/'frontend'/'app'/'page.tsx').read_text(encoding='utf-8');assert 'c?.status' in ui and 'c?.refrain' in ui and 'c?.state' not in ui
