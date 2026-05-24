## `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00012/00012`)

### Purpose
This chunk is a pure data segment of systemd’s OUI hardware database: it maps MAC address prefixes to a human-readable vendor via `ID_OUI_FROM_DATABASE`.

### Important symbols / configuration
- Record pattern is two-line pairs:
  - `OUI:<hex-prefix>*`
  - `ID_OUI_FROM_DATABASE=<vendor name>`
- The wildcard `*` means prefix match, not full MAC match.
- Prefix lengths vary in this chunk (e.g., 6-hex and longer forms like `E44CC70*`), indicating mixed IEEE allocation granularities represented in one namespace.
- Value text is free-form vendor strings (casing, punctuation, and spelling are not normalized).

### Dependencies
- Consumed by systemd hwdb tooling/runtime (compiled hwdb, queried by udev stack).
- Depends on MAC/OUI matching behavior in hwdb parser rather than executable code in this file.

### Integration role
- Provides vendor attribution enrichment for network interfaces and related devices.
- Feeds `ID_OUI_FROM_DATABASE` for downstream diagnostics, inventory, and UI/log display.
- This is the terminal chunk (`12/12`), covering late-range prefixes up to `FCFFAA*`.

### Risks / quality observations
- Boundary artifact at chunk start (`I:E43493*`) suggests this excerpt begins mid-token; do not treat first line as authoritative without previous chunk context.
- Data quality variance is visible: typos, inconsistent capitalization, duplicate-looking organizations under different spellings, and HTML-escaped entities (`&amp;`, `&quot;`).
- “Private” entries appear; these reduce attribution specificity by design.
- Any bad prefix/vendor string here directly propagates to user-visible metadata.

### Study notes
- Treat file as generated/imported reference data, not hand-maintained logic.
- For validation, check exact prefix ordering/specificity rules in hwdb matching docs and test with `udevadm hwdb --test`.
- If researching regressions, focus on:
  - prefix conflicts (short vs long),
  - vendor string churn between updates,
  - parser handling of unusual characters/escapes.
