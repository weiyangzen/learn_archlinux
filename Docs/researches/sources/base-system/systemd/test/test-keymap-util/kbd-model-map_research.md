# Research: sources/base-system/systemd/test/test-keymap-util/kbd-model-map

Source group: `group-009135-09dfbea81a4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-keymap-util/kbd-model-map`

**Purpose**
- Static mapping table used by `systemd` keymap-related tests to translate XKB-style keyboard info (`xlayout/xmodel/xvariant/xoptions`) into Linux console keymaps (`consolelayout`).
- Also supports locale-driven matching via optional BCP 47 language tags (column 6), as documented in the file header.

**Important symbols / configuration**
- Header defines schema: `consolelayout xlayout xmodel xvariant xoptions bcp47`.
- `bcp47` is optional; `-` or omission means “no language-tag mapping”.
- Repeated common option: `terminate:ctrl_alt_bksp`.
- Multi-layout rows use comma-separated `xlayout` and group toggles, e.g. `mk,us` with `grp:shifts_toggle,grp_led:scroll`.
- Locale coverage is explicit (`en-US`, `de-CH`, `sr-Cyrl-RS`, etc.), including generic tags (`en`, `de`, `sr`).

**Dependencies**
- Data-format dependency on whatever parser test-keymap-util uses (whitespace/tab-delimited fields plus comment lines).
- Semantic dependency on XKB naming conventions (`pc105`, `jp106`, `abnt2`, variants like `nodeadkeys`, `dvorak-alt-intl`).
- Historical dependency noted in comments: originally generated from `system-config-keyboard` model list.

**Integration role**
- Acts as fixture data for validating keymap resolution logic from firmware/XKB-reported keyboard metadata to vconsole keymap selection.
- BCP 47 column enables language-based fallback/selection paths in tests.

**Risks / edge cases**
- Duplicate `consolelayout` values (e.g. two `dvorak` rows with different variants) require deterministic match order in consumer logic.
- Some rows show irregular variant formatting (e.g. leading/trailing commas like `,phonetic` or `qwerty,`), which can expose parser normalization bugs.
- Mixed use of `-` placeholders vs populated fields can cause ambiguity if parser treats empty/`-` inconsistently.
- Large manual table is drift-prone versus modern upstream XKB/keymap definitions.

**Study notes**
- Treat this as authoritative test fixture, not canonical global keyboard metadata.
- Good target for tests around: exact match precedence, tag-based fallback, multi-layout/group options, and malformed-ish variant tokens.
- When researching failures, inspect both field parsing and row selection strategy (especially first-match vs best-match behavior).

