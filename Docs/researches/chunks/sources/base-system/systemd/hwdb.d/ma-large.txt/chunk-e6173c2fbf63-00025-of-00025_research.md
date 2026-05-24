### `sources/base-system/systemd/hwdb.d/ma-large.txt` (chunk `...00025-of-00025`)

- **Purpose**
  - This chunk is the tail of a large IEEE MA-L/OUI registry text dataset: MAC-prefix (`24-bit`) allocations mapped to vendor names and contact/address metadata.
  - It is data, not executable logic.

- **Important symbols / structure**
  - Repeating record pattern:
    - `XX-XX-XX   (hex)    <Organization>`
    - `XXXXXX     (base 16) <Organization>`
    - Optional multiline postal address + country code.
  - Key tokens that parsers likely depend on: `"(hex)"`, `"(base 16)"`.
  - Special assignee values appear, including `Private` and `IEEE Registration Authority`.
  - Chunk starts mid-record (`x) ... Quectel...`), confirming this is a partial view and boundary-split safe handling is required.

- **Dependencies**
  - Upstream dependency is IEEE registration data quality/format stability.
  - Downstream dependency is any importer/generator that converts this raw text into systemd hwdb entries.

- **Integration role**
  - Serves as source material for network hardware vendor attribution (MAC OUI -> vendor) in the systemd hwdb toolchain.
  - Large concentration of networking/device vendors (Cisco, Huawei, Apple, TP-Link, Arcadyan, Sagemcom, NETGEAR, etc.) indicates broad device-identity coverage.

- **Risks**
  - **Format fragility:** variable whitespace, multiline addresses, punctuation/encoding oddities, and occasional typo-like values can break naive parsers.
  - **Boundary risk:** chunked processing must preserve record continuity at chunk edges.
  - **Data staleness/churn:** vendor assignments evolve; stale snapshots reduce lookup accuracy.

- **Study notes**
  - Treat this as canonical-but-messy reference text; parse by structural markers, not fixed columns.
  - For research diffs, focus on prefix ownership changes, `Private` blocks, and repeated vendor expansions across many OUIs.
