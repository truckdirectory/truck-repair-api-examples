# Data spec

How Truck Repair Directory marks where a listing fact came from, and how rate ranges are published.

- [provenance-schema.json](provenance-schema.json): source + month for every fact (dispatch job, call, verification call, text, owner edit, website).
- [pricing-range.jsonld](pricing-range.jsonld): rate ranges as schema.org `UnitPriceSpecification` (`minPrice` / `maxPrice`, `HUR` = per hour, `SMI` = per mile). The numbers in this file are a format example, not a real business.

Rules we follow:
- Rates are ranges quoted to MTS dispatch, with the month. A single quote is shown as "1 quote". The shop confirms the final price.
- The business can claim its listing for free and edit or remove its rates.
- No personal data: no driver or customer names, phones or addresses.
