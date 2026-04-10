document.addEventListener('DOMContentLoaded', () => {
    const btnCompute = document.getElementById('btnCompute');
    const resultsGrid = document.getElementById('resultsGrid');

    btnCompute.addEventListener('click', async () => {
        btnCompute.disabled = true;
        btnCompute.textContent = 'Processing Multi-Dimensional Matrices...';
        
        try {
            const resp = await fetch('data/aleph_results.json');
            const data = await resp.json();
            
            resultsGrid.innerHTML = data.data.map(item => {
                const scoreClass = item.aleph_score >= 70 ? 'score-high' : (item.aleph_score >= 40 ? 'score-med' : 'score-low');
                const m = item.metrics;
                
                return `
                    <div class="card">
                        <div class="card-header">
                            <div class="card-title">${item.drug}</div>
                            <div class="target-iso">TARGET: ${item.target_iso}</div>
                        </div>
                        
                        <div class="aleph-score ${scoreClass}">${item.aleph_score.toFixed(1)}</div>
                        <div class="aleph-label">ALEPH SCORE (UNIVERSAL TRUTH INDEX)</div>
                        
                        <div class="metrics-grid">
                            <div class="metric"><span class="metric-label">Classical HR:</span><span class="metric-val">${item.base_hr.toFixed(2)}</span></div>
                            <div class="metric"><span class="metric-label">DML Causal HR:</span><span class="metric-val">${item.dml_hr.toFixed(2)}</span></div>
                            
                            <div class="metric"><span class="metric-label">DAG Health:</span><span class="metric-val">${m.dag_reliability.toFixed(1)}%</span></div>
                            <div class="metric"><span class="metric-label">W2 Alignment:</span><span class="metric-val">${m.w2_alignment.toFixed(2)}</span></div>
                            
                            <div class="metric"><span class="metric-label">E-Stat Strength:</span><span class="metric-val">${m.e_stat_strength.toFixed(1)}</span></div>
                            <div class="metric"><span class="metric-label">Q-Entropy:</span><span class="metric-val">${m.quantum_entropy.toFixed(3)}</span></div>
                            
                            <div class="metric"><span class="metric-label">Niche Overlap:</span><span class="metric-val">${(m.niche_overlap*100).toFixed(1)}%</span></div>
                            <div class="metric"><span class="metric-label">TDA Void Dist:</span><span class="metric-val">${m.tda_bottleneck.toFixed(1)}</span></div>
                            
                            <div class="metric" style="grid-column: span 2;">
                                <span class="metric-label">Conformal PI:</span>
                                <span class="metric-val">[${m.conformal_pi[0].toFixed(2)}, ${m.conformal_pi[1].toFixed(2)}]</span>
                            </div>
                            <div class="metric" style="grid-column: span 2;">
                                <span class="metric-label">Haytham Bounds:</span>
                                <span class="metric-val">[${m.haytham_bounds[0].toFixed(2)}, ${m.haytham_bounds[1].toFixed(2)}]</span>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
            
        } catch (e) {
            console.error('Failed to load Aleph data:', e);
            resultsGrid.innerHTML = '<div style="text-align:center; padding: 2rem; color:#ef4444;">SYSTEM FAILURE: Data matrix not found. Run Python pipeline first.</div>';
        } finally {
            btnCompute.textContent = 'Omni-Synthesis Complete';
            setTimeout(() => { btnCompute.textContent = 'Re-Initialize Omni-Synthesis'; btnCompute.disabled = false; }, 3000);
        }
    });

    // Auto-click if data exists
    btnCompute.click();
});
