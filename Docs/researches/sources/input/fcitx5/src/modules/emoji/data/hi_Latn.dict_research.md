# Research: sources/input/fcitx5/src/modules/emoji/data/hi_Latn.dict

Source group: `group-022602-cd78ef45f8aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/modules/emoji/data/hi.dict`
- **Purpose**: Hindi-localized emoji keyword dictionary for the Fcitx5 emoji module.
- **Important symbols / format clues**:
  - File is binary, not plain text.
  - First 4 bytes are little-endian uncompressed size (`532515`), followed by zlib stream (`78 9c`).
  - Decompressed payload begins with structured binary fields (e.g., `u32=3610`, then `u32=4`, then UTF-8 emoji bytes like `f0 9f 98 80`).
  - Contains Hindi keywords such as `खीस`, `चेहरा`, `दाँत`, `मुस्कान`.
- **Dependencies**: Requires the emoji module’s binary dictionary reader; depends on zlib-compressed asset handling.
- **Integration role**: Provides locale-specific search terms so Hindi queries can match emoji.
- **Risks**:
  - Easy to corrupt if edited as text.
  - Format-version mismatch would break loading.
  - Hard to review in diffs since it is serialized binary.
- **Study notes**: Treat as generated artifact; inspect by `decompress(file[4:])` and parse as little-endian records.

### `sources/input/fcitx5/src/modules/emoji/data/hi_Latn.dict`
- **Purpose**: Hindi-in-Latin-script (transliterated) emoji keyword dictionary.
- **Important symbols / format clues**:
  - Same container pattern: 4-byte uncompressed length (`191978`) + zlib payload.
  - Decompressed header shows `u32=2135` (smaller vocabulary set than `hi.dict`), `u32=4`, then emoji bytes.
  - Sample terms: `badi`, `aankhon`, `wala`, `grinning`, `face`.
- **Dependencies**: Same binary loader/compression path as other locale dicts.
- **Integration role**: Supports users typing Hindi concepts in Latin script.
- **Risks**:
  - Transliteration quality/coverage can affect match quality.
  - If `hi` and `hi_Latn` drift semantically, user experience becomes inconsistent.
- **Study notes**: Good candidate to compare against `hi.dict` for coverage parity and synonym gaps.

### `sources/input/fcitx5/src/modules/emoji/data/hr.dict`
- **Purpose**: Croatian emoji keyword dictionary.
- **Important symbols / format clues**:
  - Binary container: 4-byte uncompressed length (`290973`) + zlib.
  - Decompressed starts with structured fields similar to `hi.dict` (`u32=3610`, `u32=4`, emoji bytes).
  - Sample terms: `lice`, `nasmijano`, `smiješak`, `usta`, `zubi`.
- **Dependencies**: Fcitx5 emoji module parser for this serialized dictionary format.
- **Integration role**: Enables Croatian-language emoji lookup.
- **Risks**:
  - Unicode/diacritic handling errors can reduce search hit rates.
  - Manual patching of binary may silently break entry boundaries.
- **Study notes**: Validate normalization/case-folding behavior for accented Croatian terms during lookup tests.

### `sources/input/fcitx5/src/modules/emoji/data/hsb.dict`
- **Purpose**: Upper Sorbian emoji keyword dictionary.
- **Important symbols / format clues**:
  - Same wrapper: 4-byte uncompressed length (`342028`) + zlib stream.
  - Decompressed header resembles others (`u32=3608`, `u32=4`, first emoji bytes `f0 9f 98 80`).
  - Sample terms include Sorbian words like `wobličo`, `posměwkom`, `wočinjena`.
- **Dependencies**: Same binary dictionary decoding path.
- **Integration role**: Locale coverage for Upper Sorbian emoji search.
- **Risks**:
  - Lower-resource language data may have sparse/uneven synonym coverage.
  - Orthography variants may need explicit handling in upstream generation.
- **Study notes**: Compare token diversity vs. `hr`/`hu` to identify likely recall gaps.

### `sources/input/fcitx5/src/modules/emoji/data/hu.dict`
- **Purpose**: Hungarian emoji keyword dictionary.
- **Important symbols / format clues**:
  - Binary file with 4-byte uncompressed length (`294226`) then zlib payload.
  - Decompressed records begin with `u32=3610`, `u32=4`, emoji bytes, then keyword strings.
  - Sample terms: `arc`, `nevetés`, `mosoly`, `nyitott`, `száj`.
- **Dependencies**: Fcitx5 emoji module’s binary dict reader and compressed asset loading.
- **Integration role**: Hungarian-language emoji search and ranking input.
- **Risks**:
  - Accent-sensitive matching issues if normalization is inconsistent.
  - Binary-only diffs make semantic review difficult without decode tooling.
- **Study notes**: Add decode/regression tooling in research workflow so keyword changes can be reviewed as text before shipping.

