### `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `00004/00005`)
- **Purpose:** This is a data-only MAC vendor mapping segment (IEEE MA-M style allocations) used by systemd hardware database workflows to map MAC address blocks to organization names and postal metadata.
- **Important symbols/format:** Records follow a repeated pair pattern:  
  `XX-XX-XX (hex) <organization>` and a sub-allocation line like `YYYYYY-ZZZZZZ (base 16) <organization>`, then multiline address/country fields.  
  This chunk shows many repeated prefixes with different subranges (e.g., same OUI with multiple `000000-0FFFFF`-style slices), consistent with MA-M subdivision.
- **Configuration/data characteristics:** Pure declarative text; no executable logic. Contains vendor labels, addresses, and country codes (`US`, `CN`, `DE`, etc.), plus `Private` placeholders and many non-ASCII/garbled characters from source encoding.
- **Dependencies:** Depends on systemd hwdb ingestion/compilation tooling (text db -> binary hwdb) and downstream udev/hwdb consumers that perform MAC vendor resolution.
- **Integration role:** Acts as one shard of the medium-size OUI/vendor corpus; this chunk contributes a large portion of real-world vendor mappings that runtime lookup tools rely on.
- **Risks:**  
  1. **Data quality drift:** typos, inconsistent casing, malformed locations, mojibake (`?`, broken Unicode) can reduce trust/display quality.  
  2. **Ambiguity/duplication:** repeated org names across multiple prefixes and repeated prefixes across multiple orgs increase maintenance and conflict risk if ranges overlap.  
  3. **Partial-file context limits:** this chunk starts/ends mid-stream (last record truncated), so boundary integrity must be validated against adjacent chunks.
- **Study notes:**  
  1. Verify exact parser expectations (whitespace tolerance, UTF-8 handling, duplicate key precedence).  
  2. Cross-check how `Private` entries are treated in lookup output.  
  3. Compare with neighboring chunks to confirm no broken record joins at byte boundaries.
