# Research: sources/desktop/flatpak/po/en_GB.po

Source group: `group-009679-802f10ba9e4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/en_GB.po`

- **Purpose**: GNU gettext catalog for Flatpak’s `en_GB` locale, covering CLI help, errors, transaction prompts, repository/auth messages, portal UI text, and polkit policy strings.
- **Important symbols/configuration**:
  - PO header defines locale behavior: `Language: en_GB`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - `POT-Creation-Date: 2026-04-29` vs `PO-Revision-Date: 2019-08-24` suggests catalog lag.
  - Standard PO mechanics are heavily used: `msgid/msgstr`, `#, fuzzy`, `#~` obsolete entries, `c-format` placeholders.
  - Source references (`#:`) map each string to C/policy files across `app/`, `common/`, `portal/`, `system-helper/`.
- **Dependencies**: Gettext toolchain (`xgettext/msgmerge/msgfmt`) and Flatpak source message extraction; relies on runtime locale selection in GLib/Flatpak.
- **Integration role**: Central localization layer for almost all user-facing Flatpak text, including safety-critical authorization and install/update prompts.
- **Risks**:
  - Many `fuzzy` entries and some empty `msgstr` values indicate untranslated or stale strings.
  - Placeholder-bearing strings (`%s`, `%d`, `%u`) are high-risk if translation diverges from source format expectations.
  - Inconsistencies in style/capitalization (`URL` vs `Url`, punctuation variants) can reduce UX quality.
- **Study notes**:
  - Prioritize reviewing `fuzzy` + empty translations first.
  - Validate format-string safety (`msgfmt --check-format`) before release.
  - Reconcile old `#~` entries and refresh against current POT to reduce drift.

