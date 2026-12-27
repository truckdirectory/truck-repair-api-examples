# Truck Repair Directory API and MCP examples

Free, no API key. Attribution link to https://truckrepairdirectory.com/ required. Full docs: [truckrepairdirectory.com/developers](https://truckrepairdirectory.com/developers/).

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

## Related
[Breakdown Guide app](https://github.com/truckdirectory/breakdown-guide-app) · [Open data](https://github.com/truckdirectory/commercial-truck-breakdown-guide) · [Calls study](https://github.com/truckdirectory/truck-breakdown-calls-study)

Operated by MTS Mobile Truck Repair Service LLC. MIT license for the example code.
