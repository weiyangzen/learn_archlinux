# Research: sources/input/xkeyboard-config/po/gl.po

Source group: `group-022825-f26105540f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/po/gl.po`

**Purpose**
- Galician (`gl`) gettext catalog for `xkeyboard-config`.
- Localizes human-readable keyboard model/layout/option names and short layout indicators referenced from `rules/base.xml` and `rules/base.extras.xml`.

**Important symbols/configuration**
- Standard PO structure: `msgid` (source string) -> `msgstr` (Galician translation), with source refs like `#: rules/base.xml:...`.
- Header metadata includes:
  - `Project-Id-Version: xkeyboard-config 2.32.99`
  - `POT-Creation-Date: 2021-05-20`
  - `PO-Revision-Date: 2021-07-07`
  - `Language: gl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Contains active entries and many obsolete historical entries (`#~ msgid/...`), useful for translation history but not runtime.
- Includes identifier-like entries (`"en"`, `"ru"`, `"us"`, etc.) that are UI indicators and should stay semantically precise.

**Dependencies**
- Depends on upstream source strings in `rules/base.xml` and `rules/base.extras.xml`; key matching is by exact `msgid`.
- Consumed by gettext/i18n tooling during build/packaging (PO -> compiled catalog) and then by XKB layout-selection UIs.

**Integration role**
- Provides localized labels shown in desktop/system keyboard settings and layout pickers.
- Bridges low-level XKB rule definitions to user-facing Galician text without changing keyboard behavior itself.

**Risks / quality concerns**
- High drift risk: when upstream `msgid` text changes, translations can go stale or fall back to English.
- At least one untranslated entry is visible: `msgid "jv"` has empty `msgstr`.
- Potential terminology/typo inconsistencies in visible strings (example patterns: mixed spellings like `Colemak`/`Colemark`, indicator translation like `"us" -> "ee.uu"`), which may affect UX consistency or expected short codes.
- Very large catalog size increases chance of subtle inconsistencies across similar option groups.

**Study notes**
- For future audits, prioritize:
  - Untranslated/empty `msgstr`.
  - Indicator-code entries (`en`, `us`, etc.) where translation may be inappropriate.
  - Repeated families (same option across countries/layout variants) for consistency.
- Obsolete `#~` blocks indicate long-term churn in XKB naming; useful when comparing regressions across versions.

