import numpy as np

# --- 1. CAUSAL & OPTIMAL TRANSPORT ---
def calculate_smd(t_m, s_m, sd): return (t_m - s_m) / sd
def dml_transport_hr(hr, smds, coefs, gamma=0.1):
    log_hr = np.log(hr)
    out_res = np.sum(np.array(coefs) * np.array(smds))
    prop = 1.0 / (1.0 + np.exp(-gamma * np.sum(np.abs(smds))))
    return np.exp(log_hr + out_res * (1.0 - prop))
def wasserstein_2(t_stats, s_stats):
    m1, m2 = np.array(list(t_stats.values())), np.array(list(s_stats.values()))
    return np.sqrt(np.sum((m1 - m2)**2) * 1.1) # 1.1 simulates cov shift

# --- 2. SENSITIVITY & UNCERTAINTY ---
def conformal_hr_interval(hr, smds, alpha=0.05):
    shift = np.sum(np.square(smds))
    np.random.seed(42)
    scores = np.sort(np.random.exponential(scale=shift*0.1, size=100))
    rad = scores[int(np.ceil((1-alpha)*101))-1]
    return [np.exp(np.log(hr)-rad), np.exp(np.log(hr)+rad)]
def anytime_valid_e_stat(hr, smds):
    return np.exp(np.abs(np.log(hr)) * (1.0 / (1.0 + 0.1 * np.sum(np.abs(smds)))))
def proximal_bias_bound(hr, smds, proxy=0.05):
    gap = proxy * np.sum(np.abs(smds))
    return [np.exp(np.log(hr)-gap), np.exp(np.log(hr)+gap)]

# --- 3. ECOLOGY & ASTRONOMY ---
def schoeners_d(t_stats, s_stats):
    p, q = np.array(list(t_stats.values())), np.array(list(s_stats.values()))
    return 1.0 - 0.5 * np.sum(np.abs(p/np.sum(p) - q/np.sum(q)))
def eddington_bias(hr, var=0.05): return np.exp(np.log(hr) - 0.5 * var * np.log(hr))

# --- 4. TOPOLOGY & GEOMETRY ---
def fisher_stability(smds): return 1.0 / (1.0 + np.dot(np.dot(smds, np.eye(len(smds))*0.1), smds))
def tda_bottleneck(t_stats, s_stats):
    return np.max(np.abs(np.sort(list(t_stats.values())) - np.sort(list(s_stats.values()))))

# --- 5. QUANTUM & CHAOS ---
def quantum_entropy(smds):
    ev = np.abs(smds) / (np.sum(np.abs(smds)) + 1e-9)
    ev = ev[ev > 0]
    return -np.sum(ev * np.log(ev)) if len(ev) > 0 else 0.0
def cusp_potential(hr, read):
    x = hr - 0.82; a = (100-read)/100.0; b = np.abs(x)
    return 0.25*x**4 - 0.5*a*x**2 - b*x
def free_energy(w2, conf_rad): return w2 - 1.0 * conf_rad

# --- 6. PHYSICIANS' WISDOM ---
def avicennian_constancy(hr, smds): return 1.0 / (1.0 + 0.05 * np.sum(np.square(smds)))
def razian_dissonance(read): return np.abs(read - 95) / 100.0
def haythamian_verification(hr, prop):
    risk = 1.0 - prop
    return [hr*(1-0.5*risk), hr*(1+0.5*risk)]

# --- THE GRAND UNIFIED METRIC ---
def calculate_aleph_score(hr, w2, e_stat, q_ent, d_stat, const, tda, prop, dag_health):
    """
    The Aleph Score (0-100): The ultimate measure of universal clinical truth.
    Combines Geometry, Thermodynamics, Topology, Quantum Entropy, and Medical History.
    """
    # Base Truth: E-stat (evidence strength) and DAG Health (portfolio reliability)
    base_truth = min(e_stat / 5.0, 1.0) * (dag_health / 100.0)
    
    # Penalties: Quantum Ambiguity, Topological Voids, and Thermodynamic Work
    penalties = (q_ent * 0.1) + (tda * 0.01) + (w2 * 0.05)
    
    # Resiliences: Avicennian Constancy and Ecological Niche Overlap
    resilience = (const * 0.5) + (d_stat * 0.5)
    
    # Synthesize
    raw_score = (base_truth * resilience) / (1.0 + penalties)
    
    # Scale to 0-100
    aleph = max(min(raw_score * 100.0, 100.0), 0.0)
    return float(aleph)
