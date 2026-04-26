import json
import os
from pathlib import Path

def _expand(value):
    return Path(os.path.expandvars(value))

def _load_json(path):
    with open(path, 'r') as f:
        return json.load(f)
    return {}
    
def _save_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, indent=4)

def load_paths():
    default_paths = _load_json('data/default_paths.json')
    user_paths = _load_json('data/user_paths.json')

    merged = {**default_paths, **user_paths}

    return {key: _expand(value) for key, value in merged.items()}

PATHS = load_paths()