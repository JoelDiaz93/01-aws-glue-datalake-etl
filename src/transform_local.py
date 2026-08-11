import csv
from datetime import datetime

def transform(rows):
    out=[]
    for r in rows:
        try: monto=float(r['monto'])
        except (TypeError,ValueError): continue
        if monto <= 0: continue
        fecha=datetime.strptime(r['fecha'],'%Y-%m-%d').date().isoformat()
        out.append({'fecha':fecha,'monto':monto,'categoria':r.get('categoria') or 'Sin Clasificar'})
    return out

def main():
    with open('data/ventas_raw.csv',encoding='utf-8') as f: rows=list(csv.DictReader(f))
    print(transform(rows))
if __name__=='__main__': main()
