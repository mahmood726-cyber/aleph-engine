import json
import math
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_dashboard_uses_local_assets_and_expected_mount_points():
    html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
    app_js = (REPO_ROOT / "app.js").read_text(encoding="utf-8")

    assert "cdn.jsdelivr.net" not in html
    assert 'href="styles.css"' in html
    assert 'src="app.js"' in html
    assert 'id="btnCompute"' in html
    assert 'id="resultsGrid"' in html
    assert "data/aleph_results.json" in app_js


def test_static_payload_matches_dashboard_contract():
    payload = json.loads((REPO_ROOT / "data" / "aleph_results.json").read_text(encoding="utf-8"))

    assert payload["audit"]["methodology"]
    assert len(payload["data"]) == 6

    required_top_level = {"drug", "target_iso", "base_hr", "dml_hr", "aleph_score", "metrics"}
    required_metrics = {
        "dag_reliability",
        "w2_alignment",
        "e_stat_strength",
        "quantum_entropy",
        "niche_overlap",
        "tda_bottleneck",
        "cusp_potential",
        "eddington_hr",
        "haytham_bounds",
        "conformal_pi",
    }

    for record in payload["data"]:
        assert required_top_level <= set(record)
        assert 0.0 <= record["aleph_score"] <= 100.0
        assert record["base_hr"] > 0.0
        assert record["dml_hr"] > 0.0
        assert required_metrics <= set(record["metrics"])

        for field in required_metrics - {"haytham_bounds", "conformal_pi"}:
            assert math.isfinite(record["metrics"][field])

        for interval_name in ("haytham_bounds", "conformal_pi"):
            interval = record["metrics"][interval_name]
            assert len(interval) == 2
            assert interval[0] <= interval[1]
            assert all(value > 0.0 for value in interval)
