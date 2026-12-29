# Benchmarks

`corridor_test.py` calls the live MCP server and checks that a rural interstate exit (I-80 exit 173, Wamsutter, WY) returns truck mechanics that work along the same interstate, marked "Dispatches from", instead of an empty or car-shop list. A city exit (I-40 exit 70, Amarillo, TX) is the control case.

```bash
pip install requests
python corridor_test.py
```

No personal data is used: only public listing results.
