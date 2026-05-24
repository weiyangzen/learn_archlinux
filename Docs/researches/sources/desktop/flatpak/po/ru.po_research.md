# Research: sources/desktop/flatpak/po/ru.po

Source group: `group-009695-d6e02cd4c470`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/po/ru.po`

### Purpose
Russian gettext catalog for Flatpak user-facing text. It localizes CLI help, warnings/errors, transaction prompts, sandbox/runtime messages, portal dialogs, and polkit policy strings.

### Important symbols and configuration
- PO header metadata:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2025-08-11`
  - `Language: ru`
  - `Plural-Forms: nplurals=3; ...` (critical for Russian plural handling)
- `msgid`/`msgstr` pairs are keyed to source references like `#: app/flatpak-builtins-*.c`.
- `#, fuzzy` marks uncertain/outdated translations needing review.
- Empty `msgstr ""` entries exist for some new strings (untranslated).
- Obsolete entries are preserved as `#~ msgid` / `#~ msgstr` history.

### Dependencies
- GNU gettext toolchain and PO/MO compilation flow.
- Upstream Flatpak source strings across many modules (`app/`, `common/`, `portal/`, `system-helper/`, `oci-authenticator/`).
- Strict format compatibility with C format specifiers (`%s`, `%d`, `%u`, `%.*s`) and CLI token literals (`--flags`, `KEY=VALUE`, etc.).

### Integration role
Acts as the Russian localization layer across almost all Flatpak surfaces:
- End-user CLI UX (`install`, `update`, `remote-*`, `repo`, `run`, etc.).
- System/policy/auth prompts (polkit actions).
- Runtime/install transaction messages and diagnostics.
- OCI/auth/portal interaction messaging.

### Risks
- `fuzzy` and untranslated entries can degrade UX or fall back to English.
- Header dates suggest template is newer than translation revision; likely drift from current source.
- Placeholder or grammar mistakes in translated format strings can cause confusing output and, in worst cases, runtime format issues.
- Security/authorization prompts require high translation precision; wording ambiguity can affect user decisions.

### Study notes
- Prioritize reviewing `fuzzy` and empty translations in newer OCI/zstd/JSON/output-option strings.
- Validate placeholder parity (`msgid` vs `msgstr`) and CLI option literals unchanged.
- Check consistency of key terminology (`runtime`, `ref`, `branch`, `remote`, `summary`, `commit`) across commands.
- Obsolete `#~` entries are useful for migration context but should not be treated as active translations.

