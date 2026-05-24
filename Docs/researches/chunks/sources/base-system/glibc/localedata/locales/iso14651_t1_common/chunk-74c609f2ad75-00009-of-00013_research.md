## CHUNK: `chunk-74c609f2ad75-00009-of-00013`
**Source file:** [iso14651_t1_common](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/locales/iso14651_t1_common)

### Purpose
This chunk is a large mid-file segment of ISO 14651 collation data used by glibc locale collation rules. It defines script-specific sort order and equivalence mappings for many Unicode code points.

### Important symbols / configuration patterns
- `order_start <SCRIPT>;forward;forward;forward;forward,position` / `order_end`:
  starts/ends a script collation block, with 4-level forward collation and դիր-sensitive behavior (`position`).
- Entry shape:
  - `<Uxxxx> <Sxxxx>;<BASE>;<MIN>;<Uxxxx>`
  - Variants include `<CAP>`, `<COMPAT>`, `<FONT>`, `<AFIN>`, `<AISO>`, `<AINI>`, `<AMED>`, `<MNN>`.
- Multi-code-point decompositions are encoded explicitly, e.g. `<U09C7_09BE>`, `<U0627_0653>`.
- Compatibility and presentation forms are intentionally mapped near base letters (notably heavy in Arabic/Hebrew sections).

### What this chunk covers
- End of Glagolitic/Old Permic section.
- Full/major blocks for Georgian, Armenian, Hebrew(+Phoenician/Samaritan), and very large Arabic collation mappings (including presentation forms, ligatures, mathematical alphabet variants).
- Additional blocks: Syriac, Mandaic, Thaana, N’Ko, Tifinagh, Ethiopic.
- Large Indic coverage: Devanagari, Bengali, Gurmukhi, Gujarati, Oriya, Tamil, Telugu, Kannada, Malayalam, Sinhala, Meetei Mayek, Syloti Nagri, Saurashtra, Kaithi, Mahajani, Sharada, Khojki, Khudawadi, Multani, Grantha, Newa, Tirhuta.
- Chunk ends mid-entry (`<U000114A3 ...`), so this is a partial view.

### Dependencies / integration role
- Feeds glibc locale build (`localedef`) for `LC_COLLATE`.
- Shared collation template logic used by many locale definitions that import ISO 14651 style rules.
- Depends on stable symbolic weight namespace (`<S...>`, tags like `<BASE>`, `<COMPAT>`) and Unicode code point/decomposition conventions.

### Risks / maintenance concerns
- High fragility: small symbol/tag mistakes can break collation generation or silently alter sort behavior.
- Compatibility-heavy mappings (Arabic/Hebrew ligatures/presentation forms) can cause surprising equivalence in search/sort.
- Multi-code-point aliases must stay consistent with normalization expectations.
- Unicode evolution risk: newly added letters may be missing until template updates.

### Study notes
- Treat each `order_start` block as a script-local collation table.
- For debugging sort anomalies, first check:
  1. whether character is `<BASE>` vs `<COMPAT>/<FONT>`,
  2. whether contextual form tags (`<AISO>/<AFIN>/<AINI>/<AMED>`) are collapsing as expected,
  3. whether a composed-sequence alias (`Uxxxx_yyyy`) is mapped to the intended primary weight.

