### `sources/base-system/systemd/hwdb.d/ma-medium.txt` (CHUNK `chunk-2c54d9e8425d-00001-of-00005`, bytes `0-262144`)

- **Purpose**
  - This chunk is a raw IEEE MA-M/OUI allocation table snapshot: MAC prefix (`OUI`) + subrange (`OUI-28/MA-M range`) mapped to organization and postal address.
  - It appears to serve as source data for vendor identification, rather than executable logic.

- **Important symbols / data shape**
  - Record pattern is columnar text:
    - `XX-XX-XX (hex)` = 24-bit OUI block identifier.
    - `######-###### (base 16)` = allocated MA-M subrange under that OUI.
    - Organization name + multiline address + country code.
  - Same OUI often appears many times with different subranges and organizations.
  - `Private` entries exist (redacted/non-public allocations).
  - Data contains inconsistent formatting (spacing, punctuation, capitalization, occasional malformed lines, mixed-language text).

- **Dependencies**
  - Parsing depends on text-structure assumptions (header lines, `(hex)`/`(base 16)` markers, multiline address continuation).
  - Likely consumed by a build/update script in the systemd hwdb data pipeline (inference from location under `systemd/hwdb.d` and filename family).

- **Integration role**
  - Functions as a large lookup corpus for MAC-vendor attribution used by hardware database generation.
  - Not a runtime code module; value is in completeness/freshness and parseability.

- **Risks / quality concerns**
  - Parser fragility risk due to inconsistent rows, non-ASCII characters, typoed fields, and occasional truncated/odd lines.
  - Duplicate vendor entries across multiple OUIs/ranges and repeated entities (e.g., many `Annapurna labs` ranges) can complicate normalization.
  - Presence of placeholder states (`Select State`, `null`, blanks) indicates source quality drift.
  - Potential stale allocations if not regularly refreshed from upstream IEEE data.

- **Study notes**
  - Treat this as **upstream registry data**; avoid manual edits unless fixing parse-breaking corruption.
  - Validate any parser against edge cases in this chunk: multiline addresses, `Private` records, repeated OUI blocks, and malformed geography fields.
  - For downstream analysis, key normalization targets are OUI, range, org name canonicalization, and country extraction.
