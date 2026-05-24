# Research: sources/desktop/glib/po/he.po

Source group: `group-009943-d1f7b7975f87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/he.po`

**Purpose**
- Hebrew gettext catalog for GLib/GIO/GIRepository user-facing strings (CLI help, runtime errors, diagnostics, date/size locale strings).
- Maps `msgid` (source English) to `msgstr` (Hebrew or intentionally English fallback).

**Important symbols/configuration**
- PO header metadata is operationally important:
  - `Project-Id-Version: glib.HEAD.he`
  - `POT-Creation-Date: 2024-03-01`
  - `PO-Revision-Date: 2024-03-03`
  - `Language: he`
  - `Plural-Forms: nplurals=4; plural=(n==1 ? 0 : n==2 ? 1 : n>10 && n%10==0 ? 2 : 3);`
- Uses standard gettext constructs:
  - `msgctxt` for disambiguation (dates/months/units).
  - `msgid_plural` + `msgstr[0..3]` for Hebrew plural rules.
  - `#, c-format` entries requiring placeholder fidelity (`%s`, `%d`, `%lu`, etc.).
- Contains translator guidance comments and legacy `#~` obsolete entries.
- Notable in-file policy comment: some strings are intentionally left in English.

**Dependencies**
- Consumed by gettext/msgfmt tooling during GLib localization build/install.
- String keys depend on upstream source references (e.g., `gio/gdbus-tool.c`, `glib/gregex.c`), so source churn updates this file via POT regeneration.
- Runtime dependency is GLib i18n lookup (`LANG=he*`, locale data availability).

**Integration role**
- Central Hebrew localization layer across multiple GLib subcomponents:
  - `gio` tools (`gio`, `gsettings`, `gresource`, `gdbus`).
  - Core `glib` parsers/utilities (`gmarkup`, `gkeyfile`, `gregex`, `gspawn`, `guri`, etc.).
  - `girepository` compiler/decompiler/inspector messages.
- Directly affects UX consistency of command help and error output in Hebrew environments.

**Risks**
- Mixed translated/untranslated output can look inconsistent; many entries remain English by intent or backlog.
- `c-format` mismatch risk (placeholder order/count/type) can cause runtime formatting issues.
- Plural-form mistakes are high-impact in Hebrew due to 4-form logic.
- Locale text quality risks: bidi punctuation, quote style, and typo drift in long catalogs.
- Staleness risk when upstream adds/changes `msgid`s (missing or fuzzy translations).

**Study notes**
- Validate with `msgfmt --check --check-format` and review plural entries first.
- Prioritize high-surface strings: CLI usage/help blocks and common runtime errors.
- Audit entries where `msgstr == msgid` to confirm intentional English fallback vs untranslated debt.
- Spot-check `msgctxt` date/month/unit strings because they affect locale formatting correctness, not just wording.

