from collections import defaultdict
from decimal import Decimal

def run(rows,budget='0'):
    limit=Decimal(budget or '0');
    if not limit.is_finite() or limit<0 or limit!=limit.quantize(Decimal('.01')):raise ValueError('Invalid budget')
    months=defaultdict(lambda:{'income_cents':0,'expense_cents':0,'categories':{}})
    for r in rows:
        m=months[r['date'][:7]]; c=r['cents']; cat=r['category'] or 'Uncategorized'
        if c>=0:m['income_cents']+=c
        else:m['expense_cents']-=c;m['categories'][cat]=m['categories'].get(cat,0)-c
    def money(c):return f'{Decimal(c)/100:.2f}'
    return {k:{'income':money(v['income_cents']),'expenses':money(v['expense_cents']),'net':money(v['income_cents']-v['expense_cents']),'budget_remaining':money(int(limit*100)-v['expense_cents']) if limit else None,'spending_by_category':{c:money(n) for c,n in sorted(v['categories'].items())}} for k,v in sorted(months.items())}
