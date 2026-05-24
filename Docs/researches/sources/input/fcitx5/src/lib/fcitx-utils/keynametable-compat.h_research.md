# Research: sources/input/fcitx5/src/lib/fcitx-utils/keynametable-compat.h

Source group: `group-022571-35d92600a991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-utils/keydata.h`
- **Purpose:** Declares static keysym-to-Unicode mapping data (`keysym_to_unicode_tab`) and the reverse lookup accessor `unicode_to_keysym_tab()`.
- **Important symbols/configuration:**
  - `struct KeySymUnicode { uint16_t keysym; uint16_t ucs; }`
  - `keysym_to_unicode_tab[]`: large legacy X keysym → Unicode BMP mapping table.
  - `using UnicodeToKeySymTab = std::array<...FCITX_ARRAY_SIZE(...)>` and `unicode_to_keysym_tab()` API.
- **Dependencies:** `<array>`, `<cstdint>`, `fcitx-utils/macros.h` (`FCITX_ARRAY_SIZE`).
- **Integration role:** Core data source for low-level key symbol conversion inside `fcitx-utils`; enables consistent conversion for scripts/symbol blocks (Latin extensions, Kana, Arabic, Cyrillic, Greek, Thai, Hangul, etc.).
- **Risks:**
  - Manual table maintenance can drift from authoritative keysym definitions.
  - `uint16_t` fields imply this table only covers a subset (mostly legacy/BMP-range entries), so extended keysyms must be handled elsewhere.
  - Some historical/uncertain mappings are annotated with `???`, indicating edge cases.
- **Study notes:** Verify where `unicode_to_keysym_tab()` is built and whether lookup assumes sorted order; compare with `keylist` to detect omissions or alias divergence.

### `sources/input/fcitx5/src/lib/fcitx-utils/keylist`
- **Purpose:** Canonical textual registry of keysym names to numeric values, including aliases/deprecations and Unicode comments.
- **Important symbols/configuration:**
  - Line format is `Name <hex keysym> [comment]`.
  - Includes canonical names plus many compatibility aliases (`deprecated`, `non-deprecated alias`).
  - Covers core X keysyms, script blocks, vendor/special namespaces, and XF86/media/system keys.
- **Dependencies:** No code includes; this is data likely consumed by generation/parsing tooling in the build or source-generation path.
- **Integration role:** Upstream-like source of truth that other generated headers/tables (enums/name tables/conversion tables) are derived from.
- **Risks:**
  - High churn surface: new kernel/XF86 keys and legacy aliases increase divergence risk.
  - Typos/legacy spellings are preserved (e.g., `Ukranian_*`, `Calculater`), so consumers must intentionally tolerate them.
  - Duplicate values and alias-heavy entries can create ambiguity in reverse name selection.
- **Study notes:** Trace the parser/generator that consumes this file; confirm deterministic handling of duplicates, alias precedence, and comment-only metadata.

### `sources/input/fcitx5/src/lib/fcitx-utils/keynametable-compat.h`
- **Purpose:** Compatibility lookup table mapping legacy/normalized key-name tokens to `FcitxKeySym` constants.
- **Important symbols/configuration:**
  - `struct KeyNameListCompat { const char *name; FcitxKeySym sym; }`
  - `keyNameListCompat[]`: uppercase compact spellings and historical aliases (e.g., `KP0`, `PGUP`, `UKRANIANI`, `KANATI`).
- **Dependencies:** `fcitx-utils/keysym.h` (defines `FcitxKeySym` and `FcitxKey_*` constants).
- **Integration role:** Backward-compatibility bridge for key name parsing when old config/input naming conventions are used.
- **Risks:**
  - Manual sync burden with primary keysym/name tables.
  - Ambiguity/collision risk from many alias forms.
  - Behavior depends on parser normalization rules (case folding, underscore removal, etc.), which must stay consistent.
- **Study notes:** Check caller-side lookup order (primary vs compat table) and duplicate-name handling to ensure compatibility does not override canonical naming unexpectedly.

