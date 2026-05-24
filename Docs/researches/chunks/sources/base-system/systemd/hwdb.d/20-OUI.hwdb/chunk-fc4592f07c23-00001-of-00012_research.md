## `sources/base-system/systemd/hwdb.d/20-OUI.hwdb` (chunk `00001/00012`)

### Purpose
- Static hardware database entries mapping MAC-address OUI prefixes to human-readable vendor names.
- Provides `ID_OUI_FROM_DATABASE` metadata for devices whose MAC/OUI is known.

### Important symbols / configuration
- Match key pattern: `OUI:HHHHHH*` (hex prefix with wildcard).
- Assigned property: `ID_OUI_FROM_DATABASE=<vendor name>`.
- Header states this dataset is imported from IEEE registries:
  - `MA-L`, `MA-M`, `MA-S` assignment exports.
- Data is large, flat, declarative mapping; no logic in this file.

### Dependencies
- Consumed by `systemd-hwdb`/udev hwdb pipeline (compiled and queried as part of hardware property resolution).
- Depends operationally on valid hwdb syntax and up-to-date upstream OUI source data.

### Integration role
- Feeds vendor identity enrichment used by userspace tooling/logging/udev properties.
- Acts as a foundational lookup table reused across networking/device introspection workflows.

### Risks / quality concerns seen in this chunk
- Dataset staleness risk if IEEE imports are not refreshed.
- Inconsistent vendor naming/casing/legacy company names can create noisy downstream display/analytics.
- Potential duplicate or overlapping OUIs are expected in large registries and require deterministic first-match behavior from hwdb tooling.
- This chunk ends mid-entry (`OUI:001257*` followed by `I`), confirming it is a partial view and not independently parseable.

### Study notes
- Treat this as generated/reference data, not hand-maintained business logic.
- For debugging: verify source text entry -> compiled hwdb -> resolved udev property chain.
- If updating, preserve exact hwdb syntax and import provenance comments to keep regeneration workflow auditable.
