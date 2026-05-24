# Research: sources/input/fcitx5/src/modules/emoji/data/ru.dict

Source group: `group-022611-41174d36266c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/ru.dict`
- **Purpose:** Locale dictionary blob for the emoji module, likely Russian (`ru`) keyword/annotation lookup data.
- **Important symbols/config:** No plaintext symbols are visible; filename locale code (`ru`) is the primary configuration signal.
- **Dependencies:** Consumed by Fcitx5 emoji module runtime loader; format appears binary/compressed (repeated `x\x9c`-style zlib/deflate signature bytes in dump).
- **Integration role:** Provides language-specific emoji search terms so emoji lookup works in Russian UI/input contexts.
- **Risks:** Binary corruption is hard to detect by inspection; wrong locale mapping or stale generated data would silently degrade search quality.
- **Study notes:** Confirm exact format with `file`/loader code in `src/modules/emoji`; trace where `.dict` is loaded and whether checksums/versioning exist.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/rw.dict`
- **Purpose:** Emoji locale dictionary blob for `rw` (Kinyarwanda) search/annotation terms.
- **Important symbols/config:** Only reliable metadata is filename (`rw.dict`); payload is non-human-readable binary.
- **Dependencies:** Emoji module dictionary parser/loader; likely generated artifact rather than hand-edited source.
- **Integration role:** Enables localized emoji keyword matching for Kinyarwanda users.
- **Risks:** If generator or upstream locale data is outdated, localized search quality regresses without obvious compile errors.
- **Study notes:** Compare generation pipeline and source provenance with other locales; verify loader fallback behavior when locale dict is missing/broken.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/sc.dict`
- **Purpose:** Emoji dictionary data for `sc` locale (Sardinian), used for localized emoji lookup.
- **Important symbols/config:** No readable keys/tables in raw dump; locale code in filename is the main selector.
- **Dependencies:** Fcitx5 emoji module runtime and whichever build step emits binary `.dict` assets.
- **Integration role:** Supplies locale-specific token-to-emoji mapping for Sardinian search input.
- **Risks:** Binary format incompatibility across versions could break loading; difficult manual diff/review because content is compressed/binary.
- **Study notes:** Inspect module source for dictionary version checks and error logging paths; confirm whether dicts are regenerated from CLDR-like annotation sources.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/sd.dict`
- **Purpose:** Emoji locale dictionary for `sd` (Sindhi) keyword search.
- **Important symbols/config:** Filename is the clear config hook (`sd` locale); body is encoded binary data.
- **Dependencies:** Emoji module loader plus locale resolution logic deciding which `.dict` file to open.
- **Integration role:** Localizes emoji discovery for Sindhi terms.
- **Risks:** Locale coverage may be incomplete; malformed blob may trigger fallback to default locale and reduce UX without clear user-visible error.
- **Study notes:** Check loader callsites for fallback/telemetry; validate that `sd` is included in locale registration and packaging manifests.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/si.dict`
- **Purpose:** Emoji dictionary blob for `si` (Sinhala) localized search terms.
- **Important symbols/config:** No extractable plaintext schema from provided bytes; locale code in path/filename is key metadata.
- **Dependencies:** Same emoji dict infrastructure as other locale files; probably zlib-like compressed/generated artifact.
- **Integration role:** Enables Sinhala term matching in emoji candidate retrieval.
- **Risks:** Generated binary assets can drift from source annotations; hard to review semantic changes in code review.
- **Study notes:** For deeper research, locate dict build/generation script and validate reproducibility, source dataset version, and loader compatibility guarantees across releases.

