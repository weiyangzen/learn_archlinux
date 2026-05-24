### CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `3932160-4194304`)

- **Purpose (in this chunk):**  
  Binary ICU data segment containing locale/collation resources and charset converter metadata (not executable code).

- **Important symbols / configuration seen:**
  - Resource container markers: `ResB`, `UCol`.
  - Collation resource keys: `collations`, `standard`, `search`, `traditional`, `compat`, `Sequence`, `Version`, `%%CollationBin`.
  - Rule-like collation text with script reordering tags (examples visible): `reorder Latn Cyrl`, `reorder Arab`, `reorder Tibt`, plus many `<` relation chains.
  - Large charset alias table entries: `UTF-8/16/32`, `US-ASCII`, many `ISO-8859-*`, `windows-*`, `ibm-*`, `EUC-*`, `Shift_JIS`, `Big5`, `GBK`, `KOI8-*`, etc.

- **Dependencies / integration role:**
  - Consumed by ICU runtime in Wine’s NLS path (`wine/nls`), likely via ICU data loader APIs.
  - Supports:
    - locale-aware sorting/collation behavior,
    - script-specific ordering rules,
    - charset conversion alias resolution.

- **Risks in this region:**
  - Corruption or version mismatch can cause incorrect sort order, broken locale behavior, or failed text encoding conversions.
  - Binary opacity makes review/diff hard; accidental edits are high-risk.
  - Alias/collation changes may cause subtle regressions (search, comparison, normalization behavior).

- **Study notes / next steps:**
  - Treat file as generated/vendor data; avoid manual editing.
  - For deeper inspection, use ICU tooling (`icupkg`, `uresdump`) or targeted `strings` extraction to map bundle names and rule owners.
  - When debugging locale bugs, confirm ICU data version and compare bundle checksums between known-good and failing builds.
