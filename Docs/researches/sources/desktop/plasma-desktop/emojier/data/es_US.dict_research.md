# Research: sources/desktop/plasma-desktop/emojier/data/es_US.dict

Source group: `group-011825-53777d9c855f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/emojier/data/es.dict`

- **Purpose**
  - Primary Spanish (`es`) emoji annotation dictionary for Plasma Emojier.
  - Acts as the generic Spanish fallback for regional Spanish variants when region-specific files are absent/incomplete.

- **Important symbols / configuration**
  - Binary header then compressed payload: starts with `00 07 50 c5 78 9c` (`78 9c` indicates zlib-compressed data after a 4-byte custom prefix).
  - Size: **66,750 bytes**.
  - Installed via `emojier/data/CMakeLists.txt` (`file(GLOB EMOJI_DATA_FILES "*.dict")`).

- **Dependencies**
  - Loaded by `EmojiDict::load(...)` (in `emojidict.cpp`) from paths assembled in `emojierplugin.cpp`.
  - Resolution uses `QLocale::bcp47Name()`, `QStandardPaths::locate(...)`, and fallback chain:
    1. exact locale (`es_XX.dict`)
    2. generic language (`es.dict`)
    3. `en.dict` baseline.

- **Integration role**
  - For locales like `es_ES`, this is likely the key localized layer merged before/with `en.dict`.
  - Merge order is intentionally reverse-loaded so final emoji ordering follows `en.dict` while localized labels/keywords can override.

- **Risks**
  - Binary, generated asset: manual edits are unsafe and non-reviewable in normal diffs.
  - If stale/corrupt, search relevance and localized naming degrade silently.
  - Header/compression format mismatch would fail load at runtime.

- **Study notes**
  - Regeneration path is `emojier/data/update-emoji-data.py`.
  - Validate behavior by locale-switch tests in Emojier UI and by checking fallback warning path (`could not find emoji dictionaries.`).

---

### FILE: `sources/desktop/plasma-desktop/emojier/data/es_419.dict`

- **Purpose**
  - Spanish Latin America macro-locale dictionary (`es-419` → file naming normalized to `es_419.dict`).
  - Provides region-level LATAM terminology over generic `es`.

- **Important symbols / configuration**
  - Header + zlib payload, starts `00 02 07 ad 78 9c`.
  - Size: **22,620 bytes**.

- **Dependencies**
  - Locale fallback logic in `emojierplugin.cpp` will prefer this for `es-419` users before `es.dict`.
  - Parsed through same `EmojiDict::load` path.

- **Integration role**
  - Mid-layer localization: more specific than `es.dict`, less specific than country-level variants like `es_MX`.
  - Helps reduce mismatch between Iberian Spanish and LATAM wording.

- **Risks**
  - If entries diverge too much from `en.dict` key set, coverage holes fall through to generic/en terms.
  - Small file size relative to `es.dict` suggests partial override set; expected but worth understanding in QA.

- **Study notes**
  - Verify BCP47 normalization behavior (`-` to `_`) in runtime path construction.
  - Check if `es_419` is effectively used on target systems (depends on locale configuration).

---

### FILE: `sources/desktop/plasma-desktop/emojier/data/es_MX.dict`

- **Purpose**
  - Mexico-specific Spanish emoji dictionary.
  - Country override layer for `es-MX` locale users.

- **Important symbols / configuration**
  - Header + zlib payload, starts `00 01 80 52 78 9c`.
  - Size: **12,231 bytes**.

- **Dependencies**
  - Used first for exact locale hit (`es_MX.dict`) then falls back to `es.dict` and `en.dict`.
  - Same parser/loader path as other `.dict` files.

- **Integration role**
  - Fine-grained regional vocabulary override.
  - Keeps locale-sensitive search terms and labels closer to Mexican usage.

- **Risks**
  - Very small override set can create mixed-term UX if only subset differs from generic Spanish.
  - Binary-file QA burden: regressions only visible via runtime behavior/testing.

- **Study notes**
  - Compare runtime search hits for likely region-sensitive terms vs `es` generic to ensure intended differentiation.

---

### FILE: `sources/desktop/plasma-desktop/emojier/data/es_US.dict`

- **Purpose**
  - US Spanish locale dictionary (`es-US`) for Emojier.
  - Region-specific override tuned for Spanish in US context.

- **Important symbols / configuration**
  - Header + zlib payload, starts `00 01 a4 50 78 9c`.
  - Size: **13,703 bytes**.

- **Dependencies**
  - Exact-locale layer in fallback chain: `es_US` → `es` → `en`.
  - Runtime path location through `QStandardPaths::GenericDataLocation/plasma/emoji`.

- **Integration role**
  - Supports locale-specific terminology while preserving baseline completeness via `en.dict`.
  - Same merge-order semantics as other locale dicts.

- **Risks**
  - Potential overlap/inconsistency with `es_419` and `es` depending on user locale and file coverage.
  - Hard to diff semantically without decode tooling.

- **Study notes**
  - Useful to test with system locale explicitly set to `es_US` to confirm this file is actually selected.

---

### FILE: `sources/desktop/plasma-desktop/emojier/data/et.dict`

- **Purpose**
  - Estonian emoji annotation dictionary (`et`).
  - Provides localized names/keywords for emoji browsing/search.

- **Important symbols / configuration**
  - Header + zlib payload, starts `00 07 41 54 78 9c`.
  - Size: **68,716 bytes**.

- **Dependencies**
  - Loaded via locale lookup in `emojierplugin.cpp`; falls back to `en.dict` when needed.
  - Installed automatically as part of `*.dict` glob in data CMake.

- **Integration role**
  - Full-language localized layer likely covering most emoji entries (size comparable to larger language files).
  - Feeds UI models via `EmojiDict` structures (`m_emojis`, toned/two-tone sets).

- **Risks**
  - Corruption or schema drift affects all ET users’ search quality.
  - Binary artifact means maintainability relies on generator script correctness.

- **Study notes**
  - If investigating locale regressions, include ET because it is a relatively large/complete dict and good for coverage checks.

---

### FILE: `sources/desktop/plasma-desktop/emojier/data/eu.dict`

- **Purpose**
  - Basque/Euskara emoji annotation dictionary (`eu`).
  - Localized search/display support for Basque users.

- **Important symbols / configuration**
  - Header + zlib payload, starts `00 06 df 09 78 9c`.
  - Size: **63,284 bytes**.
  - `file` identifies it as `TTComp archive data, binary, 4K dictionary` (heuristic), consistent with compressed-binary treatment.

- **Dependencies**
  - Loaded through same locale-resolution and merge path (`eu` + `en` fallback).
  - Generated/updated by `update-emoji-data.py` workflow.

- **Integration role**
  - Language-specific localization layer with substantial coverage.
  - Works with plural locale ecosystem in `data/` and aligns with app i18n resources (`po/eu/...`) but is functionally separate from `.po` UI strings.

- **Risks**
  - Semantic drift between UI translation and emoji keyword translation can affect discoverability.
  - Non-text diffability complicates code review and provenance audits.

- **Study notes**
  - For deeper research, pair this file with generator inputs and `EmojiDict::load` decode details to map binary records to emoji/category/keywords schema.

