# Data spec

How Truck Repair Directory marks where a listing fact came from, and how vendor rates are published.

- [provenance-schema.json](provenance-schema.json): source + month for every fact (dispatch job, call, verification call, text, owner edit, website).
- [pricing-range.jsonld](pricing-range.jsonld): a rate as schema.org `UnitPriceSpecification` (`price`, `validFrom` = the date the business said it, `HUR` = per hour, `SMI` = per mile). This file is a format example only: it holds no prices. On a real listing `price` is the single number the business said, or empty when it gave none.

Rules we follow:
- A rate is published only when the business itself said that exact number to MTS dispatch on a call or in a text (or set it on its own listing). No ranges, no estimates, nothing repeated by drivers or others. Each rate carries the date it was said. The shop confirms the final price.
- The business can claim its listing for free and edit or remove its rates.
- No personal data: no driver or customer names, phones or addresses.
