### `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `chunk-e6173c2fbf63-00024-of-00025`)

**Purpose**
- This chunk is a large vendor assignment table for MAC address prefixes (mostly 24-bit OUIs), used as source data for hardware/vendor identification.
- It maps prefix → organization name, with optional postal address and country.

**Important symbols / structure**
- Repeating record pattern:
  - `XX-XX-XX (hex)` line (display form of prefix)
  - `XXXXXX (base 16)` line (same prefix without separators)
  - One or more organization/address lines
- Frequent repeated vendors with many prefixes (e.g., Cisco, Apple, Huawei, Samsung, HPE, Espressif, ZTE).
- Special values appear:
  - `Private` assignments
  - `IEEE Registration Authority` entries
  - Very old legacy OUIs (`00-00-00`, `08-00-xx`, `00-DD-xx`) mixed with modern ones.
- Chunk ends mid-record (`24-19-72   (he`), confirming this is a partial view.

**Dependencies**
- Depends on external MA/OUI allocation data quality (historical and modern IEEE/vendor records).
- Consumed by systemd hwdb build/lookup pipeline (this file is data, not executable logic).

**Integration role**
- Acts as a canonical lookup source within the repo’s systemd hwdb dataset for resolving MAC prefixes to vendor names in userland tooling/logging.
- Supports downstream identification metadata rather than runtime protocol behavior.

**Risks / quality observations**
- Data quality is uneven: typos, inconsistent capitalization/punctuation, inconsistent country/state fields, and occasional malformed lines.
- Mixed historical + contemporary records can produce stale or surprising vendor names.
- Duplicate company names across many prefixes increase maintenance burden.
- `Private`/authority entries reduce end-user clarity for identification.

**Study notes**
- For parsing, treat a record as starting at `(hex)` and ending before the next `(hex)` key.
- Do not assume normalized geography or spelling; preserve raw text fidelity.
- Validate adjacent chunks for:
  - record boundary continuity,
  - whether malformed/truncated endings are chunk artifacts vs file defects,
  - deduplication policy (if any) in later processing stages.
