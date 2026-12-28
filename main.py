"""Synthetic learning demo: R&D Analytics Dashboard."""
from dataclasses import dataclass

@dataclass
class Record:
    ident: str
    value: float
    group: str

def analyse(records):
    """Return validated per-group totals, means and flagged outliers."""
    seen=set(); groups={}; flags=[]
    for rec in records:
        if rec.ident in seen or rec.value < 0:
            flags.append(rec.ident); continue
        seen.add(rec.ident); groups.setdefault(rec.group,[]).append(rec.value)
    summary={g:{"count":len(v),"total":round(sum(v),2),"mean":round(sum(v)/len(v),2)} for g,v in sorted(groups.items())}
    return {"summary":summary,"flagged":flags,"accepted":len(seen)}

def demo():
    data=[Record("a1",12.0,"alpha"),Record("a2",18.0,"alpha"),Record("b1",7.5,"beta"),Record("a1",99.0,"alpha"),Record("x1",-3.0,"beta")]
    return analyse(data)

if __name__=="__main__":
    print(demo())
