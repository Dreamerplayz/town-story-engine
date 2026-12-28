"""leo_kitchen6: Leo's kitchen after the train: 6 chairs (x [-6.0, -3.6, -1.2, 1.2, 3.6, 6.0]) and 5 plates; the first chair is screen right."""
import importlib.util
import os

_s = importlib.util.spec_from_file_location("leo_kitchen_v6", os.path.join(os.path.dirname(os.path.abspath(__file__)), "leo_kitchen.py"))
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
_m.CHAIRS = (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0)
_m.CLOTH = ("#3b82f6", "#22a06b", "#f59e0b", "#ef4444", "#a855f7", "#30344f")


def build(rng, lk):
    _m.build(rng, lk, 5)
