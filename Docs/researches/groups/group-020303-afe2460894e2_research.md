## FILE: `sources/gaming/wine/nls/c_10002.nls`

### Purpose
- Binary NLS codepage table asset for Wine, named with codepage ID `10002`.
- By naming convention and neighboring files (`c_10000`..`c_10008`), this is very likely a Macintosh-family legacy codepage mapping table used by Windows-style charset conversion APIs in Wine.
- Not human-authored code; it is prebuilt data consumed at runtime.

### Important symbols / configuration
- No C symbols or functions are defined in this file.
- Implicit identifier is the filename/codepage ID: `10002`.
- Binary header/body pattern (observed via hex) shows:
  - Fixed header bytes.
  - Large contiguous mapping tables (including visible ASCII/byte-ordered ranges).
  - Repeated fallback/placeholder patterns (`?`) and large lookup regions, consistent with MB<->Unicode conversion tables and classification data.

### Dependencies
- Build/package dependency: listed in `sources/gaming/wine/nls/Makefile.in` as a shipped NLS artifact.
- Runtime dependency: Wine NLS/Unicode conversion paths that load `*.nls` codepage data (exact parser for this specific file is outside this file’s own content).
- Cross-file coherence dependency with other `c_*.nls` tables (uniform binary format expectations).

### Integration role
- Acts as a data backend for charset/codepage conversion behavior.
- Supports compatibility with Windows applications expecting legacy codepage behavior for codepage `10002`.
- Complements other locale/normalization/sort assets in the same directory (`locale.nls`, `norm*.nls`, `sortdefault.nls`, etc.) as part of Wine’s internationalization stack.

### Risks
- High regression risk if edited manually: opaque binary format, no inline validation hints.
- Silent correctness failures are possible (wrong byte-to-Unicode or reverse mappings) that only appear with specific text paths.
- Potential fallback-character inflation (`?`) or round-trip loss if table corruption occurs.
- Version skew risk if one `c_*.nls` file diverges from expected generator/format version.

### Study notes
- Treat as generated/binary reference data, not hand-maintained source.
- For deeper validation:
  - Identify the Wine loader/parser for `c_*.nls` format and expected table sections.
  - Compare behavior against known Windows codepage `10002` conversions using round-trip tests.
  - Diff this file against upstream Wine releases when investigating text-encoding bugs.
- Practical reverse-engineering entry points:
  - Header bytes from offset `0x00`.
  - Early ordered ranges suggesting direct byte-index tables.
  - Repeated patterned blocks indicating multiple sub-tables (forward, reverse, class/fallback).
