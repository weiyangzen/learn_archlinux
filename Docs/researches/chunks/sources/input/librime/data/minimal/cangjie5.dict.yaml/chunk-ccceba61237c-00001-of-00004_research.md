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
