## Source Chunk: `sources/desktop/gnome-control-center/po/bn_IN.po` (partial, bytes 262144–415829)

### Purpose
Bengali (`bn_IN`) gettext catalog for GNOME Control Center UI strings. This chunk localizes multiple settings panels and shell metadata, plus contains many obsolete (`#~`) historical translations.

### Important symbols / configuration
- Core gettext units: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[n]`.
- Source mapping via `#:` ties each string to C/UI/XML files (for example `panels/user-accounts/*`, `panels/wacom/*`, `shell/*`).
- Translator constraints appear in comments, especially keyword lists that must preserve semicolon format.
- Format-sensitive tokens are present and must remain intact:
  - C format placeholders: `%s`, `%d`, `%u`
  - Date/time formats: `%b %e`, `%k:%M`
  - UI mnemonic markers: `_` in labels (accelerator keys).

### Dependencies
- GNOME Control Center panel code and UI definitions referenced by `#:` entries.
- Gettext i18n pipeline for extraction, merge, and runtime lookup.
- GNOME settings components surfaced in this chunk: Thunderbolt, Universal Access, Usage, User Accounts, Wacom, shell/app metadata, GVC mixer strings.

### Integration role
This file is a cross-panel localization layer: it does not implement behavior, but directly affects visible UI text, discoverability (search keywords), accessibility wording, and clarity of security/account workflows in Bengali locale.

### Risks
- Inconsistent translation quality (many entries marked as auto/TM-copied from older projects).
- Mnemonic conflicts or misplaced `_` may break/duplicate keyboard accelerators.
- Placeholder or format-token mismatch can cause runtime formatting errors.
- Semantic drift in sensitive strings (auth/password/fingerprint/domain) could mislead users.
- Large obsolete block (`#~`) increases maintenance noise and review burden.

### Study notes
- Prioritize verification of:
  - Security/account flows (`user-accounts`, password/fingerprint/domain errors).
  - Accessibility terminology consistency (`universal-access`, zoom/cursor/screen reader).
  - Keyword lists in `.desktop.in.in` entries (semicolon-delimited search terms).
- Audit plural/context correctness (`msgid_plural`, `msgctxt`) before any cleanup.
- If modernizing, separate active vs obsolete entries to reduce translator cognitive load.
