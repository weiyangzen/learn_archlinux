# Research: sources/desktop/plasma-desktop/emojier/data/mni.dict

Source group: `group-011840-852c2bac1d68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/emojier/data/mn.dict`
- **Purpose**: Likely a locale dictionary blob for `mn` (inference from filename and directory). Intended for emoji search/annotation lookup in `emojier`.
- **Important symbols/configuration**: No readable keys/tokens in the provided dump; content appears binary/compressed. No explicit config headers are visible in plaintext.
- **Dependencies**: Depends on whatever dictionary loader/parser `emojier` uses for `.dict` files; likely requires exact binary format/version match.
- **Integration role**: Acts as language data, not executable logic; queried at runtime by emoji matching/search paths.
- **Risks**: Binary opacity (hard to review), corruption sensitivity, locale-token quality issues, Unicode normalization mismatches, and format-version incompatibility.
- **Study notes**: Next useful step is format identification (`file`, magic bytes, loader code in `emojier`) and controlled decode to inspect actual entries.

## `sources/desktop/plasma-desktop/emojier/data/mni.dict`
- **Purpose**: Likely locale dictionary for `mni` (inference from filename).
- **Important symbols/configuration**: Very small binary payload in the snippet (starts with null bytes then compressed-looking data). No readable lexical entries exposed.
- **Dependencies**: Same `.dict` parser path as other locale dictionaries.
- **Integration role**: Probably a minimal/placeholder language dataset used by locale routing/fallback in emoji search.
- **Risks**: If truly tiny, coverage may be poor; fallback behavior becomes critical. Binary format drift still applies.
- **Study notes**: Compare size/content against sibling dictionaries and verify fallback order for `mni` locale in loader logic.

## `sources/desktop/plasma-desktop/emojier/data/mr.dict`
- **Purpose**: Likely locale dictionary for `mr` (Marathi; inference by code).
- **Important symbols/configuration**: Binary/compressed blob; no direct symbols visible in plaintext dump.
- **Dependencies**: Runtime dictionary decoding plus locale selection logic.
- **Integration role**: Provides Marathi-side terms/aliases/tokens for emoji retrieval/ranking.
- **Risks**: Invisible diffs in code review, possible encoding/normalization issues for Indic scripts, and parser fragility on malformed blobs.
- **Study notes**: Verify normalization strategy (NFC/NFKC, diacritics handling) in lookup pipeline when this dictionary is loaded.

## `sources/desktop/plasma-desktop/emojier/data/ms.dict`
- **Purpose**: Likely locale dictionary for `ms` (Malay; inference by code).
- **Important symbols/configuration**: Large binary/compressed content; no plaintext metadata or token list in provided excerpt.
- **Dependencies**: Shared `.dict` loading path and locale dispatch.
- **Integration role**: Locale-specific emoji search vocabulary; likely contributes to match quality and ranking for `ms`.
- **Risks**: Large opaque blob raises maintainability/reviewability concerns; potential stale vocabulary; strict dependency on exact parser format.
- **Study notes**: Confirm generation source/tooling for `.dict` assets so updates are reproducible and reviewable (e.g., regenerate + checksum + smoke tests).

