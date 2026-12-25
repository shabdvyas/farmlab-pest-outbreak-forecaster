import math
def degree_days(temps,base=10): return [max(0.0,t-base) for t in temps]
def population(days,r=0.22,k=5000,n0=40):
    return [k/(1+((k-n0)/n0)*math.exp(-r*d)) for d in range(days+1)]
if __name__=="__main__":
    temps=[24+5*math.sin(i/6)+ (3 if i>30 else 0) for i in range(60)]  # warming spell
    dd=degree_days(temps); cum=[]; s=0
    for v in dd: s+=v; cum.append(s)
    print(f"60-day degree-days: {cum[-1]:.0f} (base 10C)")
    for gen,need in enumerate([250,500,750],1):
        day=next((i+1 for i,c in enumerate(cum) if c>=need),None)
        print(f"Generation {gen} completes (~{need} DD) on day {day}")
    pop=population(60)
    for d in (0,10,20,30,40,50,60): print(f"Day {d:2d} pest density {pop[d]:,.0f}/ha")
    print("Economic threshold 2000/ha crossed day",next(i for i,p in enumerate(pop) if p>=2000))
