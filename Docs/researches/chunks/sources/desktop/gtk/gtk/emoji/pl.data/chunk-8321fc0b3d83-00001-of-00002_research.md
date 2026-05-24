## `sources/desktop/gtk/gtk/emoji/pl.data` (chunk 1/2)

### Purpose
Binary/serialized emoji lexicon for Polish (`pl`) in GTK’s emoji subsystem.  
This chunk shows emoji entries with searchable metadata: canonical English name, Polish display name, and keyword synonyms in both languages.

### Important symbols / data structure clues
- Records are NUL-separated strings with interleaved non-text bytes (likely offsets, lengths, IDs, or index tables).
- Repeated pattern per emoji:
  1. English emoji name (e.g., `grinning face`)
  2. Polish localized name
  3. English search terms
  4. Polish search terms
- Contains modern emoji variants and many ZWJ/role/gender/accessibility forms (e.g., profession/person variants, wheelchair/cane variants, family combinations, flags, symbols).
- Includes many short code-like tokens (`143`, `lol`, `ok`, `wtf`, etc.) used to improve search recall.

### Dependencies
- Consumed by GTK emoji picker/search code (likely through GTK internal emoji data loader/indexer).
- Upstream content likely derived from Unicode/CLDR emoji names and translation assets, then compiled into this binary format.
- Relies on correct UTF-8 handling for Polish diacritics and on parser compatibility with this exact binary layout.

### Integration role
- Enables locale-specific emoji discovery in UI search (typing Polish terms should match relevant emoji).
- Serves as a runtime data asset, not hand-authored source logic.
- Must stay synchronized with:
  - emoji set/version used by GTK
  - locale files for other languages
  - parser expectations in GTK emoji code.

### Risks / quality concerns
- Binary-format fragility: manual edits can corrupt offsets/indexes.
- Localization drift: English/Polish synonym mismatches or stale wording across emoji updates.
- Recall/precision issues from slang-heavy keywords (false positives in search).
- Potential inconsistency across gender/role/family variants if generator inputs are uneven.
- Partial-chunk limitation: full file validation (trailing index/checksum/footer) cannot be confirmed here.

### Study notes
- Treat `pl.data` as generated artifact; prefer editing source generation inputs, not raw bytes.
- Compare against adjacent locale files (`*.data`) to infer record schema and verify parallel coverage.
- For reverse-engineering format:
  - inspect parser/loader in GTK emoji code first,
  - then map byte fields to string blocks using offsets from this chunk.
- Regression focus after updates:
  - Polish search hit quality,
  - new emoji presence,
  - no breakage in multi-codepoint sequences (families/flags/role variants).
