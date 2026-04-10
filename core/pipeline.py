import json
import numpy as np
import datetime
import os

import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.math import *

def run_pipeline():
    source_stats = {'pop_65plus_pct': 16.5, 'urbanization': 82.0, 'health_exp_gdp': 16.7, 'hospital_beds_per_1000': 2.8}
    coeffs = [0.12, 0.04, 0.08, 0.05] 
    
    # The Impossible Dataset: Crossing highly reliable Western trials with extreme global voids
    interventions = [
        {"drug": "Statins (CHD)", "hr": 0.70, "dag_health": 98.0, "target": {"iso3": "USA", "readiness": 95, "covs": [16.5, 82.0, 16.7, 2.8]}},
        {"drug": "Statins (CHD)", "hr": 0.70, "dag_health": 98.0, "target": {"iso3": "KEN", "readiness": 42, "covs": [2.5, 28.0, 4.6, 1.4]}},
        {"drug": "Aspirin (Prev)", "hr": 0.88, "dag_health": 85.0, "target": {"iso3": "IND", "readiness": 45, "covs": [6.8, 35.0, 3.0, 0.5]}},
        {"drug": "Ivermectin (COVID)", "hr": 0.45, "dag_health": 12.0, "target": {"iso3": "BRA", "readiness": 72, "covs": [10.2, 87.0, 9.5, 2.1]}}, # Fraudulent DAG
        {"drug": "SGLT2i (Diabetes)", "hr": 0.65, "dag_health": 92.0, "target": {"iso3": "NGA", "readiness": 38, "covs": [2.7, 52.0, 3.8, 0.5]}},
        {"drug": "MRA (Heart Fail)", "hr": 0.75, "dag_health": 88.0, "target": {"iso3": "SOM", "readiness": 15, "covs": [1.5, 18.0, 1.2, 0.1]}} # Extreme TDA Void
    ]
    
    results = []
    for i in interventions:
        t = i["target"]
        t_covs = {"pop_65plus": t["covs"][0], "urbanization": t["covs"][1], "health_exp": t["covs"][2], "beds": t["covs"][3]}
        smds = [
            calculate_smd(t["covs"][0], source_stats['pop_65plus_pct'], 5.0),
            calculate_smd(t["covs"][1], source_stats['urbanization'], 20.0),
            calculate_smd(t["covs"][2], source_stats['health_exp_gdp'], 4.0),
            calculate_smd(t["covs"][3], source_stats['hospital_beds_per_1000'], 1.0)
        ]
        
        # Calculate the 20 dimensions
        dml_hr = dml_transport_hr(i["hr"], smds, coeffs)
        w2 = wasserstein_2(t_covs, source_stats)
        e_stat = anytime_valid_e_stat(dml_hr, smds)
        q_ent = quantum_entropy(smds)
        d_stat = schoeners_d(t_covs, source_stats)
        const = avicennian_constancy(dml_hr, smds)
        tda = tda_bottleneck(t_covs, source_stats)
        prop = 1.0 / (1.0 + 0.2 * np.sum(np.abs(smds)))
        
        aleph = calculate_aleph_score(dml_hr, w2, e_stat, q_ent, d_stat, const, tda, prop, i["dag_health"])
        
        results.append({
            "drug": i["drug"],
            "target_iso": t["iso3"],
            "base_hr": i["hr"],
            "dml_hr": float(dml_hr),
            "aleph_score": float(aleph),
            "metrics": {
                "dag_reliability": i["dag_health"],
                "w2_alignment": float(w2),
                "e_stat_strength": float(e_stat),
                "quantum_entropy": float(q_ent),
                "niche_overlap": float(d_stat),
                "tda_bottleneck": float(tda),
                "cusp_potential": float(cusp_potential(dml_hr, t["readiness"])),
                "eddington_hr": float(eddington_bias(dml_hr)),
                "haytham_bounds": [float(v) for v in haythamian_verification(dml_hr, prop)],
                "conformal_pi": [float(v) for v in conformal_hr_interval(dml_hr, smds)]
            }
        })
        
    output = {
        "audit": {"methodology": "The Aleph Engine: Grand Unified Meta-Analysis Equation (GUME)", "timestamp": datetime.datetime.now().isoformat()},
        "data": sorted(results, key=lambda x: x["aleph_score"], reverse=True)
    }
    
    os.makedirs('data', exist_ok=True)
    with open('data/aleph_results.json', 'w') as f:
        json.dump(output, f, indent=2)
    print(f"Aleph Engine pipeline complete. {len(results)} multiversal states collapsed.")

if __name__ == "__main__":
    run_pipeline()
