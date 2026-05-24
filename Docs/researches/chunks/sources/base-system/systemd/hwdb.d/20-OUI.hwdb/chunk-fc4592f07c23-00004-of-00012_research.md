### `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00004-of-00012`)

**Purpose**
- This chunk is a data-only segment of systemd’s OUI hardware database: it maps MAC address prefixes to vendor names via `ID_OUI_FROM_DATABASE`.
- It enables vendor attribution from network interface MACs (for diagnostics, inventory, udev properties, and higher-level tooling).

**Important symbols / configuration**
- Record key format: `OUI:<hex-prefix>*`
- Value format: `ID_OUI_FROM_DATABASE=<vendor>`
- Prefix lengths vary in this chunk:
  - 6 hex chars (classic 24-bit OUI, e.g. `OUI:08240B*`)
  - 7+ hex chars (more specific registrations, e.g. `OUI:0826AE0*`, `OUI:0C47A90*`, etc.)
- Wildcard suffix `*` indicates prefix matching.
- Includes explicit placeholder vendors like `Private`.

**Dependencies**
- Consumed by the systemd hwdb toolchain (text hwdb source -> compiled hwdb database).
- Queried at runtime by udev/hwdb lookup logic when devices are enumerated.
- Indirectly depends on authoritative OUI assignment sources used to generate/update this file.

**Integration role**
- Acts as a normalization layer between raw MAC prefixes and human-readable vendor identity.
- Supplies `ID_OUI_FROM_DATABASE` for downstream consumers (udev properties, logs, inventory scripts).
- This chunk spans a broad vendor range (legacy and modern OEM/network vendors), showing coverage breadth rather than feature-specific behavior.

**Risks / quality concerns**
- Data staleness: vendor ownership changes over time.
- Inconsistent naming/casing/punctuation across entries (e.g., `zte corporation` vs title case; commas/periods/Unicode symbols).
- Ambiguity/maintenance risk with mixed prefix granularities; correctness depends on lookup choosing the most specific matching prefix.
- Occasional odd spellings/typos in vendor strings can affect analytics/reporting quality.
- Chunk starts/ends mid-stream (`RPRISES` at top, truncated final line), so this is not a complete logical section.

**Study notes**
- Treat this file as generated reference data, not hand-curated logic.
- For behavior analysis, focus on hwdb match precedence and how `ID_OUI_FROM_DATABASE` is consumed at runtime.
- For updates/audits, prioritize normalization rules and stale/duplicate vendor-entry detection.
