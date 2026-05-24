# Research: sources/desktop/qtbase/util/edid/qedidvendortable.py

Source group: `group-017466-db0b51d07795`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/util/edid/qedidvendortable.py`

**Purpose**
- Generator script that fetches PNP vendor IDs (`pnp.ids`) and emits a C++ private header containing EDID vendor lookup tables.
- Intended to avoid manual edits to generated vendor tables and keep Qt EDID parsing data synchronized with upstream `hwdata`.

**Important symbols / configuration**
- `url`: hardcoded source endpoint (`https://github.com/vcrhonek/hwdata/raw/master/pnp.ids`).
- Output template blocks:
  - `copyright`, `notice`
  - `header` / `footer`
  - `vendorIdHeader` / `vendorIdFooter`
  - `vendorNameHeader` / `vendorNameFooter`
  - `vendorNameOffsetHeader` / `vendorNameOffsetFooter`
- Data structures generated in C++:
  - `struct QEdidVendorId { const char id[4]; };`
  - `q_edidVendorIds[]` (sorted 3-char IDs)
  - `q_edidVendorNames[]` (NUL-separated string literals)
  - `q_edidVendorNamesOffsets[]` (offset index array, type chosen by size)
- Size/type logic:
  - `quint16` if total name bytes `< 2^16`
  - `quint32` if `< 2^32`
  - exits on overflow.

**Dependencies**
- Python stdlib only: `urllib.request`, `sys`.
- Network access required at generation time.
- Assumes tab-separated `pnp.ids` lines where field 0 is 3-char ID and field 1 is vendor name.

**Integration role**
- Build-time/maintenance utility in Qt `qtbase/util/edid`.
- Produces a private header (`QEDIDVENDORTABLE_P_H`) consumed by Qt internals for EDID vendor-name resolution.
- Includes a generated `static_assert` ensuring ID and offset array sizes match.

**Risks / fragility**
- Remote-source fragility: hardcoded GitHub raw URL can move/disappear.
- No retry/fallback or checksum validation for downloaded data.
- Parsing assumes strict formatting (`\t`, non-empty second field); malformed lines can trigger runtime failures.
- Potential C++ string-literal escaping issue if vendor names contain quotes/backslashes (not sanitized here).
- Determinism depends on upstream content at fetch time (unless pinned externally).

**Study notes**
- Data normalization is minimal but key: IDs are uppercased and must be exactly length 3.
- Sorting by `sortedVendorKeys` ensures stable lookup-table ordering.
- Offsets are computed against concatenated NUL-terminated vendor strings, matching compact table design.
- Script prints final C++ to stdout; expected workflow is redirection into the target generated header.

