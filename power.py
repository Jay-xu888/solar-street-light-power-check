"""Night schedule audit. Units: V, Ah, W, h, fractions, Wh. MIT."""
import csv
from math import isfinite

def check(stages, v=12.8, ah=40, net=.8, nights=3, pv=120, sun=3, yield_ratio=.65, label=80):
    """Stages are pairs of luminaire watts and hours. No auxiliary loads."""
    stages = list(stages)
    if not all(isfinite(x) and x > 0 for x in (v,ah,net,nights,yield_ratio,label)) or net>1 or yield_ratio>1 or not float(nights).is_integer():
        raise ValueError("Check ratings, fractions and whole nights")
    if not all(isfinite(x) and x>=0 for x in [pv,sun]+[x for row in stages for x in row]):
        raise ValueError("Negative or nonfinite input")
    h=sum(t for w,t in stages)
    e=sum(w*t for w,t in stages)
    if not 0<h<=24 or sun>24 or e<=0:
        raise ValueError("Check times and load")
    return dict(hours=h,night_Wh=e,average_W=e/h,nominal_Wh=v*ah,ideal_ceiling_W=v*ah/h,
                constant_label_Wh=label*h,available_Wh=v*ah*net,reserve_Wh=v*ah*net-nights*e,
                min_net_fraction=nights*e/(v*ah),daily_balance_Wh=pv*sun*yield_ratio-e)

def cases():
    for ah in [40, 50]:
        for m in [0,30,60,62,90,180]:
            yield ah,m,check([(30,2+m/60),(20,3),(10,3-m/60)],ah=ah)

if __name__=="__main__":
    with open("scenarios.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow(["battery_Ah","minutes_shifted",*next(cases())[2]])
        for ah,m,r in cases():
            writer.writerow([ah,m,*[round(x,8) for x in r.values()]])
