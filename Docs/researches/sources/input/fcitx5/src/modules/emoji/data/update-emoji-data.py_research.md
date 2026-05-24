# Research: sources/input/fcitx5/src/modules/emoji/data/update-emoji-data.py

Source group: `group-022615-1c1ef4ce45f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/modules/emoji/data/tr.dict`
### Purpose
Prebuilt emoji dictionary payload for locale `tr` (Turkish), used by the Fcitx5 emoji module at runtime.

### Important symbols / configuration
Binary artifact, not source code. From the generator script, expected layout is:
1. `uint32_le` uncompressed payload size.
2. zlib-compressed payload.
3. Inside payload: emoji entry count, then per-entry UTF-8 strings and keyword lists (length-prefixed).

### Dependencies
Depends on loader logic in Fcitx5 emoji module matching this exact binary schema and zlib decoding.

### Integration role
Runtime lookup data for localized emoji search/annotation matching in Turkish.

### Risks
- Opaque binary in repo makes review/diffing difficult.
- Format drift risk if loader/generator changes on one side only.
- Data freshness depends on regeneration process/version pins.

### Study notes
To inspect content meaningfully, decompress and decode via the generator’s serialization format rather than raw text view.

---

## FILE: `sources/input/fcitx5/src/modules/emoji/data/ug.dict`
### Purpose
Prebuilt emoji dictionary payload for locale `ug` (Uyghur).

### Important symbols / configuration
Same generated binary structure as other `*.dict` files (size header + zlib stream + length-prefixed records).

### Dependencies
Fcitx5 emoji data reader, zlib support, and schema compatibility with `update-emoji-data.py`.

### Integration role
Provides Uyghur-localized emoji keywords/search data for emoji input UX.

### Risks
- Hard to verify correctness without decode tooling.
- Possible stale data if not regenerated after Unicode/CLDR updates.
- Any parser/schema bug can invalidate all locale outputs.

### Study notes
Treat as derived artifact; source of truth is Unicode emoji-test + CLDR annotations.

---

## FILE: `sources/input/fcitx5/src/modules/emoji/data/uk.dict`
### Purpose
Prebuilt emoji dictionary payload for locale `uk` (Ukrainian).

### Important symbols / configuration
Binary dictionary generated from Unicode + CLDR inputs, compressed with zlib.

### Dependencies
Runtime decoder in emoji module; must agree on integer/string framing and entry ordering.

### Integration role
Enables localized emoji discovery in Ukrainian via keyword matching.

### Risks
- Non-human-readable data impedes code review.
- Regeneration reproducibility depends on pinned upstream versions and stable parsing.
- Corruption or partial updates are hard to spot by eye.

### Study notes
Best reviewed by scripted decode and spot-check against CLDR annotations.

---

## FILE: `sources/input/fcitx5/src/modules/emoji/data/update-emoji-data.py`
### Purpose
Build script that downloads Unicode emoji test data + CLDR annotation ZIP, then generates per-locale `.dict` binary files for Fcitx5 emoji module.

### Important symbols / configuration
- `EMOJI_VERSION = "14.0"`
- `CLDR_VERSION = "41.0"`
- URLs: Unicode emoji-test + CLDR zip.
- `writeData(...)`: writes 32-bit little-endian ints and length-prefixed UTF-8 strings.
- `EmojiParser.parseEmojiTest(...)`: builds:
  - `emojis` (fully-qualified emoji -> category index)
  - `variantMapping` (non-fully-qualified -> fully-qualified)
  - `categoryNames` from `# group:`
- `parseCldr(...)`: merges `annotations` + `annotationsDerived`; captures `tts` description + keyword list.
- Output format:
  - file header: uncompressed buffer length
  - body: zlib-compressed buffer of entries and annotation strings.

### Dependencies
- Python 3
- `requests`
- stdlib: `io`, `zipfile`, `glob`, `os`, `collections`, `xml.dom.minidom`, `zlib`
- Network access to unicode.org.

### Integration role
Single pipeline for producing all locale artifacts checked into this directory.

### Risks
- **Syntax bug:** `except e:` is invalid Python; should be `except Exception as e:` (or similar). As written, script is not executable.
- Uses `http://` for emoji-test URL (not HTTPS), weaker transport integrity.
- Version pins are old relative to current Unicode/CLDR; data likely stale.
- CLDR parsing is strict (`single TEXT_NODE`), may skip entries with unexpected XML node structure.
- `description` (`tts`) is used as filter but not serialized into output; downstream must not require it directly.

### Study notes
- Fix syntax issue first before any regeneration attempt.
- Consider upgrading Unicode/CLDR versions and switching all fetches to HTTPS.
- Add deterministic regeneration checks (hash/entry count) to detect upstream format changes.

---

## FILE: `sources/input/fcitx5/src/modules/emoji/data/ur.dict`
### Purpose
Prebuilt emoji dictionary payload for locale `ur` (Urdu).

### Important symbols / configuration
Derived binary blob using the same schema emitted by `update-emoji-data.py`.

### Dependencies
Fcitx5 runtime emoji dictionary parser + zlib decompression.

### Integration role
Urdu localized emoji keyword/index data for emoji picker/search.

### Risks
- Manual inspection is impractical; hidden corruption/staleness risk.
- Requires strict compatibility with generator schema and runtime parser.

### Study notes
Decode with the known binary schema for validation; do not edit manually.

---

## FILE: `sources/input/fcitx5/src/modules/emoji/data/uz.dict`
### Purpose
Prebuilt emoji dictionary payload for locale `uz` (Uzbek).

### Important symbols / configuration
Binary compressed dictionary artifact generated from CLDR/Unicode source datasets.

### Dependencies
Runtime loader compatibility and zlib decode support.

### Integration role
Supplies Uzbek emoji search metadata at input-method runtime.

### Risks
- Artifact-only changes are low-auditability.
- If regeneration script stays broken/outdated, locale data can silently lag upstream standards.

### Study notes
Regeneration pipeline health (script correctness + version updates) is more critical than per-file manual review.

