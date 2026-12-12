"""Regression test for EVLQ05/08 unverified A12/W35 COP spike."""
from __future__ import annotations

import json
from pathlib import Path

from custom_components.daikin_cycle_ml.engine.physics import datasheet_cop_at

ROOT = Path(__file__).resolve().parents[1]
DATASHEETS = ROOT / "custom_components" / "daikin_cycle_ml" / "data" / "datasheets.json"


def test_evlq_hybrid_no_unverified_a12_cop_spike():
    ds = json.loads(DATASHEETS.read_text(encoding="utf-8"))
    for model in ("evlq05cv3", "evlq08cv3"):
        pts = ds["models"][model]["points"]
        assert all(p.get("label") != "A12/W35" for p in pts), model

    res_a7 = datasheet_cop_at(ds["models"]["evlq08cv3"]["points"], 7.0, 35.0)
    assert res_a7 is not None and round(res_a7["cop"], 2) == 4.45

    res_a14 = datasheet_cop_at(ds["models"]["evlq08cv3"]["points"], 14.0, 36.6)
    assert res_a14 is not None and 4.8 <= res_a14["cop"] <= 5.5
