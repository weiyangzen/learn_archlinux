# Research: sources/desktop/mutter/po/wa.po

Source group: `group-011617-d02ad80a4ba7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/wa.po`

**Purpose**
- Walloon (`Language: wa`) gettext catalog for legacy Metacity/Mutter UI, CLI, warnings, schema descriptions, and parser/runtime errors.
- Provides localization for strings emitted across many subsystems (`theme-parser`, `prefs`, `session`, `screen`, `theme-viewer`, etc.).

**Important symbols/configuration**
- Standard PO header metadata: `Project-Id-Version: metacity`, `POT-Creation-Date: 2005-09-19`, `Content-Type: UTF-8`.
- Uses gettext conventions critical to runtime behavior:
- `msgid`/`msgstr` pairs.
- `#, c-format` entries requiring placeholder fidelity (`%s`, `%d`, `%g`, `%ld`, etc.).
- Mnemonic markers with `_` in menu labels (accelerators).
- `#, fuzzy` markers indicating potentially stale/uncertain translations.
- Many entries have empty `msgstr ""` (not translated).

**Dependencies**
- Consumed by gettext/libintl tooling during build/install of translation catalogs.
- Bound to source strings from referenced code locations (`../src/*.c` comments).
- Depends on exact msgid matching from upstream code; any msgid drift invalidates mapping.

**Integration role**
- Supplies end-user Walloon text for window manager UX and diagnostics.
- Particularly important for fatal/error paths (display loss, config parse errors, theme parse failures), where untranslated or wrong strings degrade supportability.

**Risks**
- Incomplete coverage: many untranslated strings remain empty.
- Staleness risk: very old template date; likely mismatched with modern Mutter string set.
- `fuzzy` and accelerator strings may cause UX inconsistency or key-conflict confusion.
- `c-format` safety risk if placeholders are edited incorrectly in future updates.

**Study notes**
- Prioritize auditing empty `msgstr` and `fuzzy` entries.
- Validate placeholder parity (`msgid` vs `msgstr`) and underscore accelerators.
- Treat as legacy Metacity-era catalog likely retained for historical/compat i18n coverage.

---

## `sources/desktop/mutter/po/xh.po`

**Purpose**
- Xhosa (`Language: xh`) gettext catalog for the same Metacity/Mutter surface area: menus, dialogs, keybinding/schema docs, parser errors, and runtime diagnostics.
- Much more complete translation coverage than `wa.po`.

**Important symbols/configuration**
- Header indicates Canonical-era translation effort (`PO-Revision-Date: 2005-03-22`).
- Heavy use of:
- `#, c-format` strings with many numeric/string placeholders.
- Menu accelerators (`_`) and key names (`Shift`, `Ctrl`, `Alt`, `Super`, etc.).
- Long schema/help text blocks from `metacity.schemas.in.h`, which are user-facing config documentation.
- Very few empty `msgstr` compared to `wa.po`.

**Dependencies**
- Same gettext toolchain dependency and strict msgid identity requirements.
- Tightly coupled to legacy source message inventory and line references across `../src`.

**Integration role**
- Delivers near-complete localized UX for Xhosa users, including advanced/technical messages (theme parser validation, keybinding semantics, session management warnings).
- Improves diagnosability because even low-level error strings are translated.

**Risks**
- Age/staleness: 2005-era catalog likely diverges from current Mutter strings/features.
- Long translated schema paragraphs increase risk of semantic drift if upstream behavior changed.
- Placeholder integrity remains a maintenance risk on future edits.
- Some wording quality/fluency may vary in highly technical passages.

**Study notes**
- Use `xh.po` as a stronger baseline when comparing translation completeness across locales.
- For maintenance, run automated checks for format placeholders and untranslated/fuzzy status.
- If modernizing, sync with current POT first, then revalidate keybinding/schema terminology consistency.

