import csv
from datetime import date
from decimal import Decimal

def run(path):
    rows=[]
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if not {'date','description','amount'}<=set(reader.fieldnames or []):raise ValueError('CSV needs date,description,amount; optional category')
        for i,r in enumerate(reader,2):
            try:
                day=date.fromisoformat(r['date']); amount=Decimal(r['amount']);
                if not amount.is_finite() or amount!=amount.quantize(Decimal('.01')):raise ValueError('Use finite amounts with at most two decimal places')
                rows.append({'date':day.isoformat(),'description':r['description'],'cents':int(amount*100),'category':(r.get('category') or '').strip()})
            except Exception as e:raise ValueError(f'Row {i}: {e}') from e
    return rows
