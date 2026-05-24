# Research: sources/input/fcitx5/src/modules/emoji/data/sl.dict

Source group: `group-022612-6a74f3106542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/modules/emoji/data/sk.dict`
- **Purpose:** Locale dictionary asset for the emoji module, likely Slovak (`sk`) emoji keywords/annotations used for emoji search/matching.
- **Important symbols/configuration:** No readable symbols; file is binary and appears compressed/serialized (zlib-like stream marker `x\x9c` is visible in dump). Filename locale code is the key config signal.
- **Dependencies:** Consumed by fcitx5 emoji module loader and its dictionary format reader (likely shared with other locale `.dict` assets).
- **Integration role:** Runtime data file, not executable logic; participates in locale-aware emoji lookup.
- **Risks:** Binary format/version coupling, hard-to-review diffs, corruption sensitivity, and regeneration/toolchain dependency if format changes.
- **Study notes:** Verify upstream generator and loader code to confirm schema/version checks; treat edits as generated-artifact updates, not hand edits.

## `sources/input/fcitx5/src/modules/emoji/data/sl.dict`
- **Purpose:** Locale dictionary for Slovenian (`sl`) emoji annotation/search data.
- **Important symbols/configuration:** Binary blob; no human-readable key/value entries visible. Locale identity is encoded by filename.
- **Dependencies:** Same emoji dictionary loader/path conventions as other locale `.dict` files.
- **Integration role:** Provides language-specific search terms for emoji module behavior.
- **Risks:** In-place manual editing is unsafe; format mismatch can silently break lookup or fail load at runtime.
- **Study notes:** Cross-check loader fallback behavior when `sl.dict` is missing/corrupt; confirm packaging/install includes this asset.

## `sources/input/fcitx5/src/modules/emoji/data/so.dict`
- **Purpose:** Locale dictionary for Somali (`so`) emoji keyword/search coverage.
- **Important symbols/configuration:** Serialized/compressed binary payload; no inspectable lexical entries in provided dump.
- **Dependencies:** Requires compatible binary dictionary parser in emoji module and consistent asset discovery path.
- **Integration role:** Data-plane component enabling Somali-language emoji retrieval.
- **Risks:** Hard to audit semantic changes from binary diff alone; potential regressions if generated from inconsistent CLDR/source data.
- **Study notes:** Validate provenance (generation date/source dataset) and test query quality in Somali after upgrades.

## `sources/input/fcitx5/src/modules/emoji/data/sq.dict`
- **Purpose:** Locale dictionary for Albanian (`sq`) emoji annotations.
- **Important symbols/configuration:** Binary format only; locale is inferred from filename, not internal readable tags in this dump.
- **Dependencies:** Emoji module dictionary loader and expected binary schema/version.
- **Integration role:** Supplies Albanian search tokens/aliases for emoji matching.
- **Risks:** Schema drift across fcitx5/libime versions; difficult manual review and merge conflict resolution.
- **Study notes:** Prefer deterministic regeneration workflow and checksum/size sanity checks in CI for asset integrity.

## `sources/input/fcitx5/src/modules/emoji/data/sr.dict`
- **Purpose:** Locale dictionary for Serbian (`sr`) emoji search data.
- **Important symbols/configuration:** Binary blob with compressed/serialized appearance; no readable term list available from raw dump.
- **Dependencies:** Same shared dictionary format/loader pipeline as peer locale files.
- **Integration role:** Runtime locale data for Serbian emoji query matching.
- **Risks:** Serbian may require script/variant-sensitive handling (Latin/Cyrillic) at higher layers; binary-only artifact makes that hard to verify from this file alone.
- **Study notes:** Confirm loader/query pipeline normalization rules for `sr` and validate behavior with script variants in integration tests.

