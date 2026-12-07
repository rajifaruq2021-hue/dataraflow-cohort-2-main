import hashlib
import json
import pandas as pd
from IPython.display import display
from .dataraflow_db import run_query

def q(sql: str) -> pd.DataFrame:
    return run_query(sql)

def _normalize_val(v):
    if hasattr(v, 'isoformat'):
        return v.isoformat()
    try:
        f = float(v)
        return round(f, 4)
    except:
        return str(v).strip()

class Practice:
    def __init__(self, expected, titles):
        self.expected = expected
        self.titles = titles
        self.passed = set()

    def sql(self, task_id, sql):
        if not sql or not sql.strip():
            print(f'[{task_id}] No query provided.')
            return
        title = self.titles.get(task_id, task_id)
        try:
            df = q(sql)
            try:
                display(df)
            except Exception:
                print(df)
            exp_shape, exp_hash = self.expected.get(task_id, [None, None])
            act_shape = list(df.shape)
            shape_ok = (act_shape == exp_shape)
            
            rows = [[_normalize_val(x) for x in row] for row in df.itertuples(index=False, name=None)]
            js = json.dumps(rows)
            act_hash = hashlib.sha256(js.encode('utf-8')).hexdigest()
            hash_ok = (act_hash == exp_hash)
            
            if shape_ok and hash_ok:
                print(f'✔ PASS ({act_shape[0]} rows x {act_shape[1]} cols)')
                self.passed.add(task_id)
            else:
                print(f'✘ FAIL: shape={act_shape} (expected {exp_shape}), correct={hash_ok}')
        except Exception as e:
            print(f'✘ ERROR: {e}')

    def score(self):
        total = len(self.titles)
        scored = len(self.passed)
        print('='*40)
        print(f'Practice Score: {scored} / {total} tasks passed!')
        for tid, title in self.titles.items():
            status = '✔ PASS' if tid in self.passed else '✘ NOT COMPLETED'
            print(f'  {tid} ({title}): {status}')
        print('='*40)
