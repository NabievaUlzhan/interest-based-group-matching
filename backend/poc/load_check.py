"""First look at SC-5 / NFR-02: 20 simultaneous users read group and event pages for 20 seconds.

Start the API with demo data first, then run from backend/:  python -m poc.load_check
"""
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

BASE, USERS, SECONDS = "http://127.0.0.1:8000", 20, 20
PATHS = ["/api/groups", "/api/groups/1", "/api/events/1"]


def visitor(_: int) -> list[tuple[str, float, int]]:
    results, end = [], time.perf_counter() + SECONDS
    with httpx.Client(base_url=BASE, timeout=30) as client:
        while time.perf_counter() < end:
            for path in PATHS:
                start = time.perf_counter()
                status = client.get(path).status_code
                results.append((path, (time.perf_counter() - start) * 1000, status))
    return results


with ThreadPoolExecutor(USERS) as pool:
    rows = [row for result in pool.map(visitor, range(USERS)) for row in result]
summary = {"users": USERS, "seconds": SECONDS, "requests": len(rows), "failed": sum(r[2] != 200 for r in rows)}
for path in PATHS:
    times = [ms for p, ms, _ in rows if p == path]
    summary[path] = {"p50_ms": round(statistics.median(times), 1), "p95_ms": round(statistics.quantiles(times, n=20)[-1], 1),
                     "max_ms": round(max(times), 1)}
out = Path(__file__).parent / "results" / "load_check.json"
out.write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
