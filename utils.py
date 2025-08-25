import random
import tempfile
from pathlib import Path
import shutil
import os

def ensure_tmpdir():
    base = Path(tempfile.gettempdir()) / "ytp_plus_deluxe_tmp"
    if base.exists():
        shutil.rmtree(base)
    base.mkdir(parents=True, exist_ok=True)
    return str(base)

def random_bool_with_prob(prob_percent):
    return random.random() < (prob_percent / 100.0)

def randomize_effect_selections(effect_keys, prob_percent):
    # Return dict of {key: True/False}
    return {k: (random.random() < (prob_percent / 100.0)) for k in effect_keys}

def scale_level(level_percent, min_val, max_val):
    """Scale 0-100 level_percent to [min_val, max_val]"""
    fraction = max(0.0, min(1.0, level_percent / 100.0))
    return min_val + (max_val - min_val) * fraction

def unique_temp_path(tmpdir, name):
    p = Path(tmpdir) / name
    # if exists, append random suffix
    if p.exists():
        p = Path(str(p) + "_" + str(random.randint(1000, 9999)))
    return str(p)