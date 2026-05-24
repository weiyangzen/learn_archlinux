# Research: sources/input/fcitx5/src/modules/emoji/data/bn.dict

Source group: `group-022596-a74c0863b6fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/be.dict`
- **Purpose**: Locale-specific emoji dictionary payload for `be` (Belarusian) in the Fcitx5 emoji module.
- **Important symbols/configuration**:
  - Filename locale key: `be`.
  - Binary `.dict` blob (not human-readable source text).
  - Stream appears compressed (`x…`/deflate-like bytes after a short binary prefix).
- **Dependencies**:
  - Emoji module dictionary loader.
  - Decompression path compatible with this on-disk format.
  - Locale-to-dictionary resolution (`be` lookup/fallback chain).
- **Integration role**: Supplies localized emoji search terms/labels used at runtime when emoji candidates are queried under Belarusian locale.
- **Risks**:
  - Binary corruption is hard to review manually.
  - Format/version mismatch with loader can silently break emoji lookup for this locale.
  - Regeneration drift can create large opaque diffs.
- **Study notes**:
  - Confirm loader expects this exact header/compression layout.
  - Track the generator source for reproducible rebuilds and deterministic output.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/bg.dict`
- **Purpose**: Locale-specific emoji dictionary payload for `bg` (Bulgarian).
- **Important symbols/configuration**:
  - Locale encoded by filename: `bg`.
  - Binary dictionary artifact; no direct text symbols visible.
  - Same compressed-binary pattern as other emoji `.dict` files.
- **Dependencies**:
  - Fcitx5 emoji data loading pipeline.
  - Binary decoder/decompressor used by emoji module.
  - Locale selection/fallback logic.
- **Integration role**: Enables Bulgarian emoji keyword matching and localized candidate metadata.
- **Risks**:
  - Opaque binary makes semantic review difficult.
  - Bad locale mapping could cause fallback to another language without obvious errors.
  - Potential runtime failure if blob format changes across tool versions.
- **Study notes**:
  - Verify `bg` coverage by runtime smoke test (lookup known Bulgarian emoji keywords).
  - Keep generator+loader versions aligned in build tooling.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/bn.dict`
- **Purpose**: Locale-specific emoji dictionary payload for `bn` (Bengali).
- **Important symbols/configuration**:
  - Locale key: `bn`.
  - Binary `.dict` with compressed payload characteristics.
  - No inspectable semantic entries in raw bytes.
- **Dependencies**:
  - Emoji module dictionary parser.
  - Compression/decompression support.
  - Unicode-safe query/matching path for Bengali text.
- **Integration role**: Provides Bengali emoji search terms used by Fcitx5 candidate generation.
- **Risks**:
  - Encoding/normalization issues can hide matching problems until runtime.
  - Binary diffs can mask accidental data regressions.
  - Missing/invalid blob likely degrades to fallback locale behavior.
- **Study notes**:
  - Validate normalization behavior (NFC/NFD) in query path for Indic scripts.
  - Prefer automated regression checks over manual blob review.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/br.dict`
- **Purpose**: Locale-specific emoji dictionary payload for `br` (Breton).
- **Important symbols/configuration**:
  - Locale key in filename: `br`.
  - Binary compressed dictionary asset.
  - Consistent storage style with adjacent locale files.
- **Dependencies**:
  - Fcitx5 emoji module data loader.
  - Same binary format decoder as other locale dictionaries.
  - Locale routing to `br` data.
- **Integration role**: Supplies Breton-localized emoji lookup data at runtime.
- **Risks**:
  - Locale files are easy to mis-map due to short code names.
  - Manual conflict resolution in binary files is error-prone.
  - Non-deterministic generation would cause noisy churn.
- **Study notes**:
  - Confirm locale tag handling (`br`) in resolver and fallback order.
  - Keep a deterministic generation process and checksum-based validation.

### FILE: `sources/input/fcitx5/src/modules/emoji/data/bs.dict`
- **Purpose**: Locale-specific emoji dictionary payload for `bs` (Bosnian).
- **Important symbols/configuration**:
  - Locale key: `bs`.
  - Binary `.dict` artifact, compressed/serialized form.
  - Similar byte-level structure to other emoji locale dictionaries.
- **Dependencies**:
  - Emoji dictionary loading/decompression implementation.
  - Locale-aware lookup/fallback in emoji module.
  - Runtime Unicode string matching for Bosnian keywords.
- **Integration role**: Provides Bosnian emoji keyword indexing for candidate search.
- **Risks**:
  - Loader incompatibility or truncation can break locale-specific emoji search.
  - Hard-to-audit binary updates increase regression risk.
  - Fallback may hide missing `bs` data in testing.
- **Study notes**:
  - Add locale-specific runtime checks to ensure `bs` data is actually selected.
  - Document source-of-truth generation path for this blob format.

