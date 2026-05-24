# Research: sources/desktop/flatpak/po/hi.po

Source group: `group-009684-0dd369d5eed1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/hi.po`

**Purpose**
- Hindi (`hi`) gettext catalog for Flatpak UI/CLI strings.
- Maps English `msgid` text from Flatpak sources to Hindi `msgstr` so runtime messages, prompts, errors, and help output are localized.

**Important symbols/configuration**
- Header metadata defines catalog behavior:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2024-06-08`
  - `Language: hi`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Source references (`#:`) tie entries to C files (for example `app/flatpak-builtins-*.c`, `common/*.c`, `portal/*.c`).
- Flags matter operationally:
  - `#, fuzzy` indicates uncertain/outdated translations.
  - `#, c-format` marks format-string entries requiring placeholder safety.
- Contains active entries plus obsolete ones (`#~ msgid`/`#~ msgstr`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and Flatpak i18n build flow.
- Runtime integration with locale environment and libintl/gettext loading of compiled `.mo` files.

**Integration role**
- Localizes nearly all user-facing Flatpak surfaces:
  - install/update/uninstall flows
  - remote/repo management
  - build/export/sign commands
  - portal/system-helper policy prompts
  - transaction progress/errors/warnings
- Because strings span many modules, this file is a cross-cutting UX layer for Hindi users.

**Risks**
- Multiple untranslated entries (empty `msgstr ""`) will fall back to English.
- `fuzzy` entries may be semantically wrong after upstream msgid changes.
- Format-string safety risk if placeholders/order (`%s`, `%d`, `%1$s`) diverge from source.
- Terminology inconsistency across many command domains can reduce CLI clarity.
- Catalog age mismatch (`POT` 2026 vs `PO` revision 2024) suggests drift from upstream strings.

**Study notes**
- Prioritize QA on:
  - all `fuzzy` entries
  - empty `msgstr`
  - `c-format` lines with positional placeholders
  - security/policy prompts and destructive-action confirmations
- Validate with `msgfmt --check` and runtime smoke tests under `LANG=hi_IN.UTF-8`.
- Keep glossary consistency for core terms (runtime, branch, ref, remote, commit, permissions).

