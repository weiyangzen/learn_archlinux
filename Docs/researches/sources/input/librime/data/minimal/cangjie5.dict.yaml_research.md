# Research: sources/input/librime/data/minimal/cangjie5.dict.yaml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/input/librime/data/minimal/cangjie5.dict.yaml`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/input/librime/data/minimal/cangjie5.dict.yaml/chunk-ccceba61237c-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/input/librime/data/minimal/cangjie5.dict.yaml/chunk-ccceba61237c-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/input/librime/data/minimal/cangjie5.dict.yaml/chunk-ccceba61237c-00003-of-00004_research.md` |
| 4 | 786432-789090 | `Docs/researches/chunks/sources/input/librime/data/minimal/cangjie5.dict.yaml/chunk-ccceba61237c-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ccceba61237c-00001-of-00004`

## `sources/input/librime/data/minimal/cangjie5.dict.yaml` (chunk 1/4) — Research Notes

### Purpose
- Rime dictionary source for **Cangjie 5** (`name: "cangjie5"`), combining single-character mappings with phrase-encoding metadata.
- Serves as both a lexicon and an **encoder rule base** for generating phrase codes from character codes/stems.

### Key configuration and symbols
- Core header:
  - `version: "0.17"`
  - `sort: by_weight`
  - `use_preset_vocabulary: true`
  - `max_phrase_length: 7`
  - `min_phrase_weight: 100`
- Columns:
  - `text`, `code`, `stem`
  - Many rows are 2-column; some include explicit 3rd-field stem/alternate-tail forms.
- Encoder:
  - `exclude_patterns: '^x.*$', '^z.*$'` (not used for phrase code composition).
  - Rules by phrase length:
    - 2-char: `AaAzBaBbBz`
    - 3-char: `AaAzBaBzCz`
    - 4–10 char: `AaBzCaYzZz`
  - `tail_anchor: "'"` enables tail extraction from anchored structure codes like `ab'gr`.
- File comments explain phrase extraction strategy (head/tail/sub-head variants), and how structural markers/auxiliary glyphs should be handled.

### Data shape observed in this chunk
- Very large mapping body of CJK characters (traditional + simplified variants), grouped in Cangjie code order.
- Contains many duplicate/variant entries sharing codes, and rows with alternate anchored forms.
- Includes non-CJK symbol blocks (Kana/Greek/Cyrillic/punctuation/special forms) toward the end, many under `z*` namespaces (consistent with encoder exclusion).

### Dependencies
- Depends on Rime dictionary parser/compilation pipeline understanding:
  - YAML front matter + `...` section split.
  - `columns` layout and optional stem field.
  - Encoder formula language and anchor semantics.
- Functionally tied to schemas/translators that load `cangjie5` and consume phrase encoder output.

### Integration role
- Acts as a foundational IME asset in `librime/data/minimal`, likely a default/minimal distributable dictionary.
- Balances direct character lookup and auto phrase coding; punctuation/symbol namespaces are intentionally present but excluded from phrase composition.

### Risks / quality concerns
- High-maintenance manual data: duplicate/conflicting mappings and variant characters can introduce ambiguous candidates.
- Anchor-dependent tails (`'`) are easy to break if tooling normalizes/removes punctuation.
- Large table size may impact compile/load time in constrained builds.
- Mixed script/symbol coverage in one file increases accidental regression risk when editing.
- This chunk is partial; last lines are truncated, so end-of-block integrity cannot be validated here.

### Study notes for next chunks
- Verify full-file integrity (duplicate policy, malformed rows, truncation artifacts).
- Check how `stem` is populated/used beyond this chunk and whether formulas rely on consistent 3rd-column availability.
- Confirm `z*` symbol namespaces are intentionally excluded everywhere and not needed by downstream phrase-building logic.

### Chunk 2: `chunk-ccceba61237c-00002-of-00004`

### CHUNK Research Notes — `sources/input/librime/data/minimal/cangjie5.dict.yaml` (bytes `262144–524288`)

**Purpose (in this chunk)**
- This is dictionary payload data: mappings from Han characters to Cangjie 5 input codes.
- The visible content is almost entirely lexical entries, not YAML metadata/config.

**Observed structure**
- Dominant format is `character<TAB>code`, e.g. `䱿	nfjjl`, `㢟	nkylm`, `𣊫	aaaa`.
- Codes are lowercase alphabetic Cangjie sequences (mostly 1–5 chars).
- Includes BMP and non-BMP ideographs (many rare CJK Extension chars like `𣊫`).
- Duplicates/multi-maps are present:
  - Same character with multiple codes (e.g. `㢟	nkylm` and `㢟	nkyv`).
  - Same code for multiple characters (normal for IME candidate sets).
- First visible line begins with replacement character `�	nfivl`, indicating chunk boundary/encoding split or upstream data corruption at this byte window.

**Dependencies**
- Consumed by Rime/Librime dictionary loader (`.dict.yaml` parser + Cangjie translator pipeline).
- Depends on valid UTF-8 and stable delimiter formatting (tabs/newlines).
- Depends on header/config sections elsewhere in file (not visible in this chunk).

**Integration role**
- Provides candidate lookup table for the “minimal cangjie5” dictionary.
- Works with schema/prism/user dictionaries to produce candidate lists at typing time.

**Risks**
- Encoding integrity risk (notably the leading `�` line in this chunk).
- Formatting risk: replacing tabs with spaces or accidental line-wrap breaks entry parsing.
- Duplicate/ambiguous mappings can affect candidate ordering/UX if sort/weight metadata is inconsistent elsewhere.
- Rare-character-heavy payload may increase memory/indexing cost.

**Study notes**
- For full validation, inspect beginning of file for YAML keys (`name`, `version`, sort/candidate settings, etc.).
- Run UTF-8 validation and dedupe checks on full file, especially around chunk boundaries.
- If troubleshooting candidate quality, audit repeated code clusters and multi-code entries for the same character.

### Chunk 3: `chunk-ccceba61237c-00003-of-00004`

## `sources/input/librime/data/minimal/cangjie5.dict.yaml` (chunk `ccceba61237c-00003-of-00004`)

**Purpose**
- This chunk is part of the Cangjie 5 dictionary body: mostly `漢字<TAB>cangjie_code` mappings for single-character input.

**Important symbols / structure observed**
- Two-column lexical rows, e.g. `字<TAB>mn...`.
- Codes are lowercase alphabetic sequences (often 1–5 chars), consistent with Cangjie shape decomposition.
- Many rare/Extension characters (`𣩀`, `𩼭`, etc.) indicate broad Unicode coverage.
- Repeated characters with multiple codes exist (example pattern seen multiple times), implying alternative decompositions/aliases.
- Chunk starts with `���` (replacement glyph), likely byte-split/encoding boundary artifact from chunk extraction.

**Dependencies**
- Consumed by Rime/Librime dictionary tooling (schema deploy/build pipeline).
- Depends on strict text encoding and delimiter correctness (UTF-8 + tab-separated entries) for successful dictionary compilation.

**Integration role**
- Provides direct char→code lookup entries used by Cangjie input candidate generation.
- This section appears to be mid-body data, not metadata/header (no `name/version/sort` keys visible here).

**Risks / quality concerns**
- Encoding integrity risk at chunk boundary (`���`) can break compile or silently drop a key.
- Duplicate keys with multiple codes and many-to-one mappings may affect ranking/ambiguity behavior if not expected by deploy logic.
- Rare astral-plane chars require full UTF-8-safe tooling/editor handling.

**Study notes**
- Entry ordering appears roughly grouped by code prefixes (`mn*`, `mo*`, `mp*` … then later `o*`, `p*`, `q*`, `r*`, etc.), useful for auditing by code family.
- For validation, check full-file uniqueness/duplication policy and run dictionary build to catch malformed rows near chunk seams.

### Chunk 4: `chunk-ccceba61237c-00004-of-00004`

### CHUNK Notes — `sources/input/librime/data/minimal/cangjie5.dict.yaml` (chunk `00004/00004`)

**Purpose**
- This chunk is a dictionary-entry block: each line maps one Han character/variant to a Cangjie code (`<char>\t<code>`).
- It appears to be the tail of the file and focuses on very rare/extension ideographs and symbols.

**Important symbols / configuration visible in chunk**
- Core structure is tab-delimited pairs, e.g. `𫐠	yd`, `𫍀	yrc`, `𪫳	yvp`.
- Codes are heavily concentrated under `y...` prefixes, suggesting this section groups entries in that code space.
- There are apparent duplicate-code cases mapping multiple characters to the same code (normal for IME candidate lists), e.g. `ygph` appears for different characters.
- First visible line has a replacement-like glyph `��	ybta`, which may indicate an encoding/glyph issue in source or rendering.

**Dependencies**
- Depends on Rime/Librime dictionary parsing conventions for `.dict.yaml` entry lines.
- Requires Unicode-safe handling and fonts that support CJK Extension characters; otherwise entries may render as tofu/replacement symbols.
- Depends on full-file YAML header/config (not present in this chunk) for dictionary metadata and behavior.

**Integration role**
- Serves as lexical data, not executable logic.
- Likely broadens Cangjie5 coverage with low-frequency characters so they can be input via corresponding codes in Rime schema builds.

**Risks**
- Potential encoding corruption risk (`��` line) can break lookup quality or introduce invalid entries.
- Rare-character support is environment-dependent (font/display), which can make QA difficult.
- Duplicate mappings increase candidate ambiguity; ordering behavior depends on full dictionary/sorting config not shown here.

**Study notes**
- Verify the full file header and global options in earlier chunks (name/version/sort/use settings).
- Validate this tail block with a dictionary build/check step to catch malformed lines.
- Audit replacement/tofu-like entries and confirm whether they are intentional compatibility placeholders or data errors.
