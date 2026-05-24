## `sources/desktop/glib/glib/gunidecomp.h` (chunk `chunk-609423e2bf0b-00003-of-00003`)

### Purpose
This chunk is a generated Unicode decomposition data payload for GLib. It encodes how many precomposed/compatibility code points decompose into one or two code points, supporting Unicode normalization behavior.

### Important symbols and configuration
- `decomposition_step`:
  - `ch`: source code point to decompose.
  - `a`, `b`: decomposition result code points (`b == 0` means single-code-point decomposition).
- `static const decomposition_step decomp_step_table[]`:
  - Large mapping table covering many scripts and symbol blocks.
  - Includes canonical-style decompositions (e.g., Latin letters + combining marks), and compatibility-style decompositions (e.g., CJK compatibility ideographs in `0xF900...`, `0x2F800...` ranges).
- Preceding string blob (visible at chunk start):
  - Null-terminated UTF-8 entries with explicit offsets.
  - Contains multilingual tokens/symbols (Arabic forms, kana-related marks, punctuation, phonetic symbols, CJK forms, etc.).
  - This is likely referenced by index tables elsewhere in the same header.

### Dependencies
- Uses GLib Unicode scalar type `gunichar`.
- Intended to match Unicode normalization/decomposition rules from Unicode data generation.
- No runtime logic in this chunk; it is data consumed by normalization code elsewhere.

### Integration role
- Acts as a core lookup backend for decomposition during text normalization and equivalence handling.
- Enables cross-script canonicalization behavior needed by search/sort/compare and text processing in GLib-based stacks.
- The `#endif /* DECOMP_H */` confirms this is the end of a guarded generated header.

### Risks
- High risk if manually edited: table integrity/order/offset coupling can break lookups.
- Unicode version drift risk: if generator/data version changes, stale tables can produce incorrect normalization.
- Memory footprint and cache behavior risk due to very large static tables.
- Implicit contract risk: consumers may rely on ordering for fast lookup (not shown here, but strongly suggested by table form).

### Study notes
- Treat this file as generated artifact, not hand-authored business logic.
- To understand behavior, study the lookup/search functions that consume `decomp_step_table` in GLib normalization code.
- Pay attention to distinctions between canonical decomposition mappings and compatibility mappings (especially CJK compatibility blocks and symbolic forms).
