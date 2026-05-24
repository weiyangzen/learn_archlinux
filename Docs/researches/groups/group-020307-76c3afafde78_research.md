### `sources/gaming/wine/nls/c_10017.nls`
- **Purpose**: Binary NLS code-page table for **code page 10017** (Mac-family Cyrillic/Ukrainian mapping). It defines byte↔Unicode conversions and character classification/case data used by Wine’s locale/text APIs.
- **Important symbols/config**:
  - No source-level symbols (data-only binary blob).
  - Filename-encoded code page ID (`10017`) is the key selector used by NLS loaders.
  - Visible Cyrillic Unicode range entries (`U+04xx`) indicate this table targets Cyrillic script behavior.
- **Dependencies**:
  - Consumed by Wine NLS runtime (code-page conversion paths such as ANSI/OEM multibyte handling).
  - Coupled with Unicode normalization/case tables and locale APIs in Wine (`kernel32`/`ntdll` text conversion paths).
- **Integration role**: One member of the `wine/nls/c_*.nls` table set; loaded on demand when applications request that specific code page.
- **Risks**:
  - Any byte-level corruption causes silent mojibake, broken round-trip conversion, or app compatibility regressions.
  - Manual edits are high-risk because format fields/offsets are opaque in raw view.
- **Study notes**:
  - Treat as generated artifact; verify upstream generator/tooling before changes.
  - Validate with round-trip tests (`byte -> Unicode -> byte`) and edge bytes `0x80–0xFF`.

### `sources/gaming/wine/nls/c_10021.nls`
- **Purpose**: Binary NLS table for **code page 10021** (Mac Thai family), providing mapping and character metadata for Thai text conversion.
- **Important symbols/config**:
  - Data-only file; no callable symbols.
  - Filename selects code page `10021`.
  - Presence of Thai block code points (`U+0E..`) in the dump aligns with Thai script mappings.
- **Dependencies**:
  - Wine multibyte conversion and locale subsystems that resolve requested code pages at runtime.
  - Interacts with higher-level APIs expecting Windows-compatible code-page semantics.
- **Integration role**: Enables legacy Thai-encoded app text handling under Wine where Unicode-native paths are not used.
- **Risks**:
  - Incorrect mappings can break rendering/input/search behavior for Thai legacy apps.
  - Hard to review in diff form; binary changes require targeted conversion tests, not visual inspection.
- **Study notes**:
  - Confirm exact CP semantics against Windows behavior/reference fixtures.
  - Include punctuation/control-byte mapping checks, not just letters.

### `sources/gaming/wine/nls/c_10029.nls`
- **Purpose**: Binary NLS table for **code page 10029** (Mac Central Europe), used for Central/Eastern European legacy encodings.
- **Important symbols/config**:
  - No textual symbols; structured binary table.
  - Filename code page ID `10029` is the principal configuration key.
  - Dump includes Latin Extended characters consistent with Central European coverage.
- **Dependencies**:
  - Wine code-page loader/conversion routines and locale-sensitive casing/classification logic.
  - Compatibility depends on consistency with other NLS data files and Unicode core tables.
- **Integration role**: Supports non-Unicode app compatibility for CE-language text paths (file names, UI strings, registry/text APIs).
- **Risks**:
  - Mapping drift vs Windows can cause subtle interoperability issues (sorting, case folding, data exchange).
  - Binary artifacts are easy to desync from generator/versioned sources.
- **Study notes**:
  - Prefer regeneration from canonical tables rather than hand-patching.
  - Add/keep regression fixtures for representative CE characters and round-trip fidelity.
