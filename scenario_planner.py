import numpy as np
def run_scenarios(baseline, scenarios, n_sims=1000, seed=42):
    rng=np.random.default_rng(seed)
    results={}
    for name,sc in scenarios.items():
        revenues=[]; costs=[]; profits=[]
        for _ in range(n_sims):
            demand=baseline["demand"]*rng.normal(sc["demand_mult"],sc["demand_vol"])
            price=baseline["price"]*(1+rng.normal(sc.get("price_change",0),0.02))
            cost=baseline["unit_cost"]*(1+rng.normal(sc.get("cost_change",0),0.03))
            rev=demand*price; total_cost=demand*cost+baseline["fixed_costs"]
            revenues.append(rev); costs.append(total_cost); profits.append(rev-total_cost)
        p=np.array(profits)
        results[name]={"avg_profit":round(np.mean(p),0),"p5_profit":round(np.percentile(p,5),0),
                       "p95_profit":round(np.percentile(p,95),0),"loss_prob":round(np.mean(p<0)*100,1),
                       "avg_revenue":round(np.mean(revenues),0)}
    return results
if __name__=="__main__":
    baseline={"demand":10000,"price":50,"unit_cost":30,"fixed_costs":50000}
    scenarios={"optimistic":{"demand_mult":1.2,"demand_vol":0.1,"price_change":0.05,"cost_change":-0.02},
               "base_case":{"demand_mult":1.0,"demand_vol":0.1,"price_change":0,"cost_change":0.03},
               "recession":{"demand_mult":0.75,"demand_vol":0.2,"price_change":-0.10,"cost_change":0.05},
               "supply_crisis":{"demand_mult":1.0,"demand_vol":0.15,"price_change":0.08,"cost_change":0.20}}
    for name,r in run_scenarios(baseline,scenarios).items(): print(f"{name}: avg=${r['avg_profit']:,}, P5=${r['p5_profit']:,}, loss_risk={r['loss_prob']}%")
