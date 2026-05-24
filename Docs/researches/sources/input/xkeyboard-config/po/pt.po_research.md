# Research: sources/input/xkeyboard-config/po/pt.po

Source group: `group-022835-f1d30cd82b52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/po/pt.po`

### Purpose
Portuguese (`pt_PT`) gettext catalog for `xkeyboard-config`, translating human-facing XKB model/layout/option names from `rules/base.xml` and `rules/base.extras.xml` into Portuguese for desktop keyboard settings UIs and tooling.

### Important symbols and configuration
- PO header metadata is current and explicit: `Project-Id-Version: xkeyboard-config-2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-06`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Core structure is standard gettext:
  - `msgid` = source English token.
  - `msgstr` = Portuguese translation.
  - Source anchors like `#: rules/base.xml:...` bind each string to upstream XML rule entries.
- Includes active translations plus many obsolete entries (`#~ msgid`/`#~ msgstr`) preserving historical strings for translator context.
- Keyboard indicator codes (`"us"`, `"pt"`, `"ru"`, etc.) are generally preserved literally in `msgstr`, while display labels are localized.

### Dependencies
- Upstream string sources: `rules/base.xml`, `rules/base.extras.xml`.
- Gettext toolchain and PO editors (header shows `Poedit 3.4.2`).
- Runtime consumers: XKB/X11 stack and desktop environment keyboard configuration frontends that read localized xkeyboard-config catalogs.

### Integration role
Acts as the localization layer between canonical XKB rule identifiers and Portuguese UI text. It does not change key behavior directly; it affects discoverability/usability of keyboard models, language layouts, and advanced options in localized interfaces.

### Risks
- Terminology consistency drift across thousands of entries (e.g., mixed handling of “layout/disposição”, “dead keys/teclas mortas”, country adjectives).
- Typographic/orthographic defects can slip in at scale; visible examples in this snapshot include likely typos such as `masOS`, `actau`, and malformed forms like `Maltŝ`.
- Obsolete blocks can mislead maintenance if reused without checking whether upstream IDs were renamed/removed.
- Any mismatch between updated POT and stale translations can cause fallback to English in UI.

### Study notes
- For research or QA, treat this as data-mapping content, not executable logic.
- High-value review points are:
  - recently added/changed `msgid`s (around 2026 POT bump),
  - untranslated/fuzzy anomalies,
  - consistency of technical terms for modifier keys and level-selection options.
- If building tooling, parse by reference comments (`#:`) to correlate Portuguese terms back to exact XKB rule nodes.

