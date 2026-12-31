# Truck Repair Directory API and MCP examples

Free, no API key. Attribution link to https://truckrepairdirectory.com/ required. Full docs: [truckrepairdirectory.com/developers](https://truckrepairdirectory.com/developers/). OpenAPI 3.1 spec: [api/v1/openapi.json](https://truckrepairdirectory.com/api/v1/openapi.json). Listings now include `from_our_calls` (truck work confirmed on a call, night answer month, exact rates the business said to our dispatch, with dates) where we have it.

## Try it live

[Highway Exit & Mile Marker Lookup](https://truckdirectory.github.io/trd-exit-lookup/): free web app built on this API. Type an exit or mile marker and see the nearest listed truck repair shops. [Source code](https://github.com/truckdirectory/trd-exit-lookup).

## REST API

| Endpoint | What it returns |
|---|---|
| `GET /api/v1/place?q=Dallas, TX` | Coordinates for a town, ZIP or postal code |
| `GET /api/v1/categories` | Service categories |
| `GET /api/v1/shops?lat=..&lng=..&service=..&limit=..` | Closest listings for a point and service |
| `GET /api/v1/shop/{slug}` | One listing |

```bash
curl "https://truckrepairdirectory.com/api/v1/place?q=Dallas,%20TX"
curl "https://truckrepairdirectory.com/api/v1/shops?lat=30.33&lng=-81.66&service=heavy-duty-towing&limit=5"
```

```python
import requests
B = "https://truckrepairdirectory.com/api/v1"
p = requests.get(f"{B}/place", params={"q": "Dallas, TX"}).json()
print(p)
s = requests.get(f"{B}/shops", params={"lat": 32.78, "lng": -96.80, "service": "mobile-truck-repair", "limit": 5}).json()
print(s)
```

```javascript
const r = await fetch("https://truckrepairdirectory.com/api/v1/shops?lat=32.78&lng=-96.80&service=mobile-truck-repair&limit=5");
console.log(await r.json());
```

Show the results with a visible link to the listing page on truckrepairdirectory.com.

## MCP server (for AI assistants)

URL: `https://truckrepairdirectory.com/mcp` (Streamable HTTP). Tools: `find_truck_service`, `get_listing`, `breakdown_help`, `lookup_place`, `list_services`, `how_to_list_your_shop`.

Add it as a custom connector in Claude or ChatGPT, or in any MCP client config:

```json
{ "mcpServers": { "truck-repair-directory": { "url": "https://truckrepairdirectory.com/mcp" } } }
```

Also available: `https://findtrucksservice.com/mcp`.

## Copy-paste examples (all tested against the live servers, Dec 2026)

| File | What it does |
|---|---|
| [examples/curl_examples.sh](examples/curl_examples.sh) | 3 MCP calls with plain curl: I-80 exit 173 WY mobile repair, "reefer not cooling" near Dallas, place lookup |
| [examples/python_mcp_client.py](examples/python_mcp_client.py) | Same calls from Python with `requests`, no SDK |
| [examples/adk_agent.py](examples/adk_agent.py) | Google Agent Development Kit agent using the MCP server through `McpToolset` |
| [examples/cursor_mcp.json](examples/cursor_mcp.json) | Cursor / any client that takes a remote MCP URL |
| [examples/claude_desktop_config.json](examples/claude_desktop_config.json) | Claude Desktop config file (through `mcp-remote`); in Claude you can also add the URL as a custom connector |

Example questions to ask an assistant once it is connected:
1. "Find a mobile diesel mechanic near I-80 exit 173 in Wamsutter, WY."
2. "My reefer is not cooling near Dallas, TX. Is that a roadside fix, and who is close?"
3. "Air leak, can't build air, I-35 near Laredo TX. What should I do?"

## Data spec
[spec/](spec/): where each listing fact came from (provenance) and how vendor rates are published as schema.org `UnitPriceSpecification`.

## Benchmark
[benchmarks/corridor_test.py](benchmarks/corridor_test.py): live test that a rural I-80 exit in Wyoming returns mechanics working along the interstate ("Dispatches from"), with a city exit as control.

## Related
[Exit lookup app](https://truckdirectory.github.io/trd-exit-lookup/) · [Google developer profile](https://g.dev/truckrepairdirectory) · [Breakdown Guide app](https://github.com/truckdirectory/breakdown-guide-app) · [Open data](https://github.com/truckdirectory/commercial-truck-breakdown-guide) · [Calls study](https://github.com/truckdirectory/truck-breakdown-calls-study)

Operated by MTS Mobile Truck Repair Service LLC. MIT license for the example code.
