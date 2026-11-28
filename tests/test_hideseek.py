import pytest
import game.hideseek as mod

CASES = [
    ("cooldown_unified_clock", (1,)),
    ("collider_switch_gate", (1,)),
    ("material_refcount", (1,)),
    ("transform_state_sync", (1,)),
    ("fade_time_param", (1,)),
    ("hit_volume_calib", (1,)),
    ("load_hideseek", (1,)),
    ("transform_prop", (1,)),
    ("resolve_tag", (1,)),
    ("present_hideseek", (1,)),
    ("validate_hideseek", (1,)),
    ("metrics_hideseek", (1,)),
    ("audit_hideseek", (1,)),
    ("fallback_hideseek", (1,)),
    ("determinism_hideseek", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
