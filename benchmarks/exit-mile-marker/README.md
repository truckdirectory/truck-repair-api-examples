# Exit and mile marker lookup test

50 real roadside locations (30 interstate exits, 20 mile markers) picked at random from truck breakdown job records. Can your tool find them?

| Truck Repair Directory lookup, 2026-12-30 | Tested | Found | Within 25 miles |
|---|---|---|---|
| Exits | 30 | 28 | 24 |
| Mile markers | 20 | 18 | 17 |

Run it: `python run_benchmark.py` (Python 3, nothing to install, no API key).

**How it is scored.** Each record has a highway spot and a town. We measure the straight-line distance from the point the tool returns to that town. 25 miles is a loose limit because drivers often name the nearest town they know.

**Limits.** We improved our lookup using these same records just before this test, so it is our own check, not an independent one. The records are typed by hand, and some misses are errors in the record itself. Most points are calculated between known exits, so they are close, not exact. Do not use them to dispatch emergency services.

**Privacy.** Highway, exit or mile marker, and town only. No names, phone numbers, companies or dates.
