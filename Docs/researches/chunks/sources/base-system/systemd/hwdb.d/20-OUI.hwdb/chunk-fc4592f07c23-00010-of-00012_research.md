### `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00010/00012`)

- **Purpose**
  - This chunk is a vendor lookup table mapping MAC address prefixes (`OUI:...*`) to a normalized property: `ID_OUI_FROM_DATABASE=...`.
  - It provides human-readable manufacturer attribution for network hardware identifiers.

- **Important symbols / configuration**
  - `OUI:<hex-prefix>*`: match key for MAC-prefix ranges.
  - `ID_OUI_FROM_DATABASE=<vendor>`: exported value for matched devices.
  - Prefix lengths vary (for example 6-hex and 7-hex forms), indicating both classic OUI-style and finer-grained allocations in the same database.
  - Data is declarative only; no control flow in this file chunk.

- **Dependencies**
  - Consumed by the systemd hwdb pipeline (compiled database + udev/property lookup path).
  - Depends on consistent hwdb syntax and parsers that understand key/value blocks and globbed prefix matches.

- **Integration role**
  - Acts as a shared identity/enrichment source for device metadata across the base system.
  - Enables downstream tooling/logging/UI to display vendor names instead of raw MAC prefixes.

- **Risks / quality concerns observed in this chunk**
  - Vendor naming is not canonicalized (case/style variants, punctuation differences, legacy names).
  - Presence of generic placeholders like `Private` reduces attribution usefulness.
  - Some textual artifacts/encoding quirks appear (for example HTML-escaped text, unusual punctuation), which can leak into displayed metadata.
  - Duplicate/near-duplicate organization labels across multiple prefixes can complicate analytics/grouping.

- **Study notes**
  - This segment is high-volume registry content (roughly `9C...` through `C0...` ranges in the excerpt), not logic-heavy code.
  - For deeper validation, compare adjacent chunks for:
    - global header/comment conventions,
    - sort/order policy,
    - duplicate-prefix handling and update provenance patterns.
