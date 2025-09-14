# backend/services/allocation.py
import random
from typing import List, Dict
from backend.models.source_page import SourcePage

def _thompson_sample(a: float, b: float) -> float:
    # Fallback sampler using simple approximation when numpy/scipy not guaranteed
    # Use mean + small noise as a simple proxy (replace with proper beta sampling later)
    mean = a / (a + b)
    noise = random.uniform(-0.03, 0.03)
    return max(0.0, min(1.0, mean + noise))

def recommend_allocation(pages: List[SourcePage], total: int) -> Dict[str, int]:
    if not pages:
        return {}
    samples = []
    for p in pages:
        a = p.a or 1.0
        b = p.b or 1.0
        y = _thompson_sample(a, b) * max(p.audience_fit or 0.5, 0.1)
        samples.append((p.id, max(y, 0.0001)))
    ssum = sum(y for _, y in samples)
    alloc = {}
    for pid, y in samples:
        alloc[str(pid)] = max(0, int(round(total * y / ssum)))
    # fix rounding
    diff = total - sum(alloc.values())
    if diff != 0:
        # assign the remainder to the best sampled page
        best = max(samples, key=lambda t: t[1])[0]
        alloc[str(best)] = alloc.get(str(best), 0) + diff
    return alloc
