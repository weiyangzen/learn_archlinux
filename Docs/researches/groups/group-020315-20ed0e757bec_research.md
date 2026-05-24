## FILE: `sources/gaming/wine/nls/c_20949.nls`

- **Purpose**: Binary NLS table for Windows code page **20949** (`x-cp20949`, Korean Wansung). It encodes conversion and locale behavior data used by Wine’s NLS layer.
- **Important symbols/configuration (implicit, not named in-file)**:
  - Header/metadata block at file start (version/offset-style layout).
  - Large byte/word mapping tables (includes extensive non-ASCII ranges).
  - Heavy use of fallback `?` (`0x003F`) entries indicating unmapped/undefined points.
  - Case/collation/classification-style tables appear later in the blob (patterned alphabetic transforms and category-like blocks).
- **Dependencies**:
  - Consumed by Wine runtime NLS loaders (code-page conversion + text APIs).
  - Coupled to parser expectations for `.nls` binary layout (offsets, table lengths, endianness).
- **Integration role**:
  - Supports `MultiByteToWideChar`/`WideCharToMultiByte` behavior for CP20949.
  - Feeds compare/sort/case-mapping behavior for legacy Korean text paths in Windows-compatible apps.
- **Risks**:
  - Binary format is opaque and fragile; manual edits are high risk.
  - Fallback-heavy regions imply potential lossy conversion on round-trip.
  - Legacy Korean encoding edge cases (Wansung/EUC-KR compatibility expectations) can cause subtle app regressions.
- **Study notes**:
  - Treat as generated/binary data, not hand-maintained source.
  - Validate via round-trip tests with representative Korean samples and undefined-byte handling.
  - Prefer regeneration from authoritative mapping definitions over direct blob patching.

## FILE: `sources/gaming/wine/nls/c_21866.nls`

- **Purpose**: Binary NLS table for Windows code page **21866** (**KOI8-U**, Ukrainian Cyrillic).
- **Important symbols/configuration (implicit, not named in-file)**:
  - Clear single-byte identity region for ASCII (`0x00–0x7F`).
  - 256-entry SBCS mapping behavior with Cyrillic/box-drawing/alternate entries in upper half.
  - Embedded uppercase/lowercase and accent-folding tables (visible patterned Latin fold strings like `AAAAAA...`, `aaaaaa...`).
  - Additional char-type/collation-like tables with many placeholder/unassigned entries.
- **Dependencies**:
  - Same Wine NLS conversion and locale APIs as other `c_*.nls` assets.
  - Tight binding to Windows-compatible `.nls` table schema.
- **Integration role**:
  - Enables KOI8-U text decode/encode paths and locale transforms for Cyrillic content.
  - Required for compatibility with legacy Ukrainian/Russian-era software expecting CP21866 behavior.
- **Risks**:
  - Any table mismatch can break conversion fidelity or case/compare semantics.
  - Undefined-byte handling defaults can silently replace data with `?`.
  - Binary diffs are hard to review; regression risk is high without vector tests.
- **Study notes**:
  - Verify against known KOI8-U mapping vectors and round-trip conversion tests.
  - Confirm sort/case behavior with mixed Cyrillic + punctuation samples.
  - Keep provenance documented (source mapping/spec vs generated blob).

**Reference (code page IDs):**
- Microsoft code page identifiers: https://learn.microsoft.com/windows/win32/intl/code-page-identifiers
- KOI8-U / CP21866 context: https://wutils.com/encodings/koi8-u

