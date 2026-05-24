### `sources/gaming/wine/nls/c_860.nls`
**Purpose**
- Binary NLS table for code page **860** (DOS Portuguese).  
- Provides byte↔Unicode conversion and character property/case mapping data for Wine’s Windows-compatible NLS behavior.

**Important symbols/configuration**
- Filename convention `c_<codepage>.nls` is the key selector used by NLS loaders.
- Leading bytes appear to encode the code page id (`0x035C` = 860), consistent with file naming.
- Contains identity-like ASCII region (`0x20`–`0x7E`) plus extended-byte mapping tables.
- Structure appears table-driven (conversion tables + large classification/folding blocks), not human-editable source.

**Dependencies**
- Consumed by Wine NLS/runtime locale conversion paths (e.g., code-page conversion APIs).
- Behavior depends on callers selecting CP860 explicitly or via locale defaults.

**Integration role**
- Enables legacy DOS/ANSI Portuguese text compatibility in Wine apps, installers, and console tools.

**Risks**
- Binary corruption silently breaks conversion behavior.
- Wrong table selection causes mojibake/data round-trip loss.
- Hard to diff/review manually; requires tooling-based validation.

**Study notes**
- Treat as generated/binary artifact.
- Validate via round-trip tests (`byte -> Unicode -> byte`) for CP860 edge bytes.
- Compare against authoritative code page mappings before any regeneration.

---

### `sources/gaming/wine/nls/c_861.nls`
**Purpose**
- Binary NLS table for code page **861** (DOS Icelandic).
- Supplies conversion/casing/classification data for CP861 text handling.

**Important symbols/configuration**
- Header bytes appear to carry `0x035D` (861), matching filename.
- Same binary schema as other `c_*.nls` files: ASCII identity segment + extended character mappings + property tables.
- No readable source-level symbols; semantics are positional in the binary format.

**Dependencies**
- Used by Wine locale/code-page conversion internals when CP861 is requested.
- Coupled to Wine’s NLS file parser/loader expectations.

**Integration role**
- Preserves compatibility for Icelandic legacy software/data encoded in DOS CP861.

**Risks**
- Mis-encoding of Icelandic letters can break UI text, filenames, and import/export behavior.
- Binary format fragility: even small byte shifts can invalidate table offsets/interpretation.
- Limited observability without dedicated decoding tools.

**Study notes**
- Verify special Icelandic characters and case-fold behavior explicitly.
- Keep parity checks against Windows/reference mappings as regression guardrails.

---

### `sources/gaming/wine/nls/c_862.nls`
**Purpose**
- Binary NLS table for code page **862** (DOS Hebrew).
- Encodes byte mappings and character metadata for Hebrew DOS text compatibility.

**Important symbols/configuration**
- Header appears to encode `0x035E` (862), aligned with filename.
- Shares common NLS binary layout with 860/861; differences are mapping content.
- Includes large non-ASCII mapping/property regions relevant to Hebrew characters.

**Dependencies**
- Loaded by Wine NLS conversion stack for CP862 operations.
- Interacts with higher-level rendering/input paths that consume converted Unicode text.

**Integration role**
- Critical for Hebrew legacy applications, console output, and data interchange in Wine environments.

**Risks**
- CP862 conversion errors can cause severe readability/data issues.
- Hebrew introduces additional display-direction/context concerns outside raw conversion (downstream rendering/UI handling).
- Binary-only asset is difficult to audit manually and easy to regress unintentionally.

**Study notes**
- Prioritize tests around Hebrew letters, punctuation, and round-trip fidelity.
- Separate concerns: this file handles mapping data; bidi/display correctness must be validated in rendering layers.
