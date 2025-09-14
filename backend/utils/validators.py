# backend/utils/validators.py
def req(data: dict, field: str):
    if field not in data:
        raise ValueError(f"Missing required field: {field}")
    return data[field]

def as_int(data: dict, field: str, default: int = 0) -> int:
    try:
        return int(data.get(field, default))
    except Exception:
        return default

def as_float(data: dict, field: str, default: float = 0.0) -> float:
    try:
        return float(data.get(field, default))
    except Exception:
        return default

def as_bool(data: dict, field: str, default: bool = False) -> bool:
    v = data.get(field, default)
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        return v.lower() in ("1", "true", "yes", "y", "on")
    return bool(v)
