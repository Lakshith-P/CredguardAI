"""Static submission check. Run from project root: python scripts/verify_submission.py"""
from pathlib import Path
import json, ast, sys

ROOT = Path(__file__).resolve().parents[1]
checks = []

def check(name, ok, detail=''):
    checks.append((name, bool(ok), detail))

nb_path = ROOT / 'notebooks' / 'final_ml_project.ipynb'
try:
    nb = json.loads(nb_path.read_text(encoding='utf-8'))
    headings = [ ''.join(c.get('source', [])) for c in nb['cells']
                 if c.get('cell_type') == 'markdown' and ''.join(c.get('source', [])).startswith('## ') ]
    code_cells = [c for c in nb['cells'] if c.get('cell_type') == 'code']
    syntax_ok = True
    for cell in code_cells:
        ast.parse(''.join(cell.get('source', [])))
    check('Notebook has 33 CA4 sections', len(headings) == 33, f'{len(headings)} headings')
    check('Notebook code cells parse', syntax_ok, f'{len(code_cells)} code cells')
except Exception as exc:
    check('Notebook parses', False, str(exc))

for rel in ['backend/app.py','frontend/src/App.tsx','frontend/src/styles.css','README.md',
            'CA4_TRACEABILITY_MATRIX.md','reports/CA4_PROJECT_REPORT_TEMPLATE.md',
            'reports/CA4_Project_Report_Template.docx','architecture.png','VIVA_PREPARATION.md','frontend/public/videos/credguard-3d-overview.mp4','artifacts/data_quality.json']:
    check(f'File exists: {rel}', (ROOT / rel).exists())

try:
    ast.parse((ROOT/'backend'/'app.py').read_text(encoding='utf-8'))
    check('Backend Python syntax', True)
except Exception as exc:
    check('Backend Python syntax', False, str(exc))

print('\nCredGuard AI static submission check')
for name, ok, detail in checks:
    print(('PASS' if ok else 'FAIL'), '-', name, ('('+detail+')' if detail else ''))
print(f'\n{sum(ok for _,ok,_ in checks)}/{len(checks)} checks passed.')
print('Note: this script does not train the model or replace runtime/API/frontend verification.')
sys.exit(0 if all(ok for _,ok,_ in checks) else 1)
