## `sources/base-system/systemd/hwdb.d/ma-medium.txt` (chunk `2c54d9e8425d-00003-of-00005`)

- **Purpose:** This chunk is a large slice of the IEEE MA-M vendor allocation dataset used for MAC/EUI vendor attribution. It maps assignment prefixes to organization names and postal metadata.
- **Data model / symbols:** Repeating record pattern:
  - `XX-XX-XX (hex)` = 24-bit base prefix namespace.
  - `YYYYYY-YYYYYY (base 16)` = assigned sub-range under that base (typically a 1M-address MA-M window such as `A00000-AFFFFF`).
  - Following indented lines = organization + address/country.
- **Important configuration characteristics:** The file is plain text, order-sensitive, and normalization-sensitive. Multiple records can share the same `XX-XX-XX` with different subranges and different assignees. Some records are explicitly `Private`.
- **Dependencies:** This data depends on upstream IEEE registration content and downstream parsers/generators in the systemd hwdb pipeline (likely consumed to build MAC-vendor lookup entries used by udev/hwdb at runtime).
- **Integration role:** Acts as source-of-truth input for hardware identity enrichment: converting observed MAC prefixes to vendor labels in system diagnostics/device metadata.
- **Risks observed in this chunk:** Encoding and data-quality issues are common (`?` replacement chars, mixed locales, inconsistent punctuation/casing, malformed fields like “Select State”, duplicate entities with variant spellings, truncated/incomplete addresses). Parsers must be robust to malformed lines and repeated prefixes.
- **Study notes:** Treat this as a registry feed, not curated app data. For reliable processing, validate line grammar, preserve full range semantics (do not collapse by OUI only), and design deduplication rules carefully to avoid losing legitimate multi-range assignments. This chunk starts/ends mid-record, so boundary handling is required when reconstructing full-file context.
