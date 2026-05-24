# Research: sources/desktop/flatpak/po/oc.po

Source group: `group-009690-b184c11c36f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/oc.po`

**Purpose**
- Occitan (`oc`) gettext catalog for Flatpak user-facing strings.
- Localizes CLI, transaction logs, errors, portal prompts, and policy/authentication messages.

**Important symbols/configuration**
- Standard PO header metadata:
  - `Language: oc`, `Content-Type: UTF-8`, `X-Generator: Poedit 3.2.2`
  - `POT-Creation-Date: 2026-04-29` vs `PO-Revision-Date: 2023-03-14` (catalog appears behind template).
- Source references (`#:`) map each string to C files across `app/`, `common/`, `portal/`, `system-helper/`.
- Flags:
  - `#, c-format` entries require exact placeholder compatibility (`%s`, `%d`, etc.).
  - `#, fuzzy` marks uncertain/outdated translations.
  - `#~` marks obsolete historical entries retained for translator context.
- Many `msgstr ""` entries are currently untranslated.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime locale loading.
- Flatpak binaries/modules that emit these messages (CLI commands, transaction engine, portal, policy helper).

**Integration role**
- Single localization layer for a very broad Flatpak surface:
  - Command help/options (`install`, `update`, `run`, `remote-*`, `build-*`, etc.).
  - Runtime/install/update/uninstall diagnostics.
  - Security/policy and parental-control authentication prompts.
- If locale `oc` is active, these strings are used at runtime; missing ones fall back to source language.

**Risks**
- Staleness risk: template is newer than translation revision, so newer strings are likely untranslated.
- UX consistency risk from mixed translated/untranslated output.
- Functional risk if `c-format` placeholders or escapes (`\n`) are altered incorrectly.
- Sensitive wording risk in auth/policy messages if fuzzy or ambiguous translations are shipped.

**Study notes**
- Prioritize reviewing:
  1. Empty `msgstr` entries.
  2. All `fuzzy` entries.
  3. `c-format` strings with multiple placeholders.
  4. Security/authorization text in `system-helper/*.policy.in` and transaction prompts.
- Validate with `msgfmt --check` after updates to catch placeholder/format issues early.

