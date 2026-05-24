# Research: sources/input/fcitx5/src/modules/emoji/data/ig.dict

Source group: `group-022603-5ac32e83b6d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/modules/emoji/data/hy.dict`
- **Purpose:** Binary emoji dictionary payload for locale `hy` (Armenian), used by the emoji module for localized lookup/matching.
- **Important symbols/config:** No plaintext symbols in this view; file appears to contain a compressed stream (`x\x9c` signature visible) with a small binary header/prefix.
- **Dependencies:** Requires the emoji module’s dict loader and decompression path (likely zlib/deflate handling).
- **Integration role:** Runtime data file selected by language code; contributes Armenian emoji keyword search quality.
- **Risks:** Hard to review in diffs, corruption is not obvious, and malformed compressed data can break lookup for this locale.
- **Study notes:** Verify by extracting header + inflate stream, then validate parsed record count and sample terms against expected Armenian locale output.

### `sources/input/fcitx5/src/modules/emoji/data/ia.dict`
- **Purpose:** Locale-specific emoji dictionary for `ia` (Interlingua).
- **Important symbols/config:** Begins with binary prefix then `x\x9c` compressed data; content is non-human-readable in source form.
- **Dependencies:** Same loader/decompressor path as other emoji `.dict` assets.
- **Integration role:** Supplies Interlingua keyword mapping so emoji completion/search works in that locale.
- **Risks:** Binary-only changes are opaque; easy to ship bad data without obvious code-level signals.
- **Study notes:** Decompress and inspect token structure; compare with neighboring locale dicts for schema consistency.

### `sources/input/fcitx5/src/modules/emoji/data/id.dict`
- **Purpose:** Emoji dictionary data for `id` (Indonesian).
- **Important symbols/config:** Compressed binary blob (`x\x9c` present), with no directly inspectable lexical entries here.
- **Dependencies:** Emoji data reader + decompression + parser in fcitx5 emoji module.
- **Integration role:** Provides Indonesian aliases/keywords used during emoji candidate generation.
- **Risks:** Locale regressions are difficult to detect from raw diff; decoding/parsing failures likely surface only at runtime.
- **Study notes:** Inflate and sample frequent emoji terms; confirm encoding and normalization behavior expected by parser.

### `sources/input/fcitx5/src/modules/emoji/data/ig.dict`
- **Purpose:** Emoji dictionary payload for `ig` (Igbo).
- **Important symbols/config:** Binary + compressed content; human text not visible in current artifact.
- **Dependencies:** Shared emoji dict loading pipeline.
- **Integration role:** Enables Igbo-localized emoji search terms.
- **Risks:** Potential stale/missing translations; binary corruption not readily visible in code review.
- **Study notes:** Decode and verify that key emoji categories have non-empty Igbo terms; check fallback behavior if entries are sparse.

### `sources/input/fcitx5/src/modules/emoji/data/is.dict`
- **Purpose:** Emoji dictionary for `is` (Icelandic).
- **Important symbols/config:** Non-plaintext compressed dict stream (`x\x9c` pattern), likely generated artifact.
- **Dependencies:** Same runtime decompression/parsing stack as other locale dict files.
- **Integration role:** Icelandic search index for emoji suggestions.
- **Risks:** Binary artifact churn can hide semantic changes; locale-specific breakage may only appear in user-facing search.
- **Study notes:** Inflate and diff against previous generated output semantically (term-level), not byte-level.

### `sources/input/fcitx5/src/modules/emoji/data/it.dict`
- **Purpose:** Emoji dictionary for `it` (Italian).
- **Important symbols/config:** Appears as compressed binary data with header/prefix; no direct readable entries in this snapshot.
- **Dependencies:** Emoji module loader, decompressor, and dict parser.
- **Integration role:** Italian keyword/alias mapping for emoji lookup and ranking.
- **Risks:** Large locale dictionaries can affect load time/memory; binary diffs make regression review weak without decoding.
- **Study notes:** Decompress and run structural validation (entry count, duplicate handling, malformed row detection), then sample-search common Italian terms to confirm behavior.

