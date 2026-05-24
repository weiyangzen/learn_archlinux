# Research: sources/desktop/flatpak/po/pt_BR.po

Source group: `group-009693-2d13056684e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/flatpak/po/pt_BR.po`

**Purpose**
- Brazilian Portuguese (`pt_BR`) localization catalog for Flatpak CLI/core components.
- Maps English `msgid` strings to Portuguese `msgstr` for user-facing output: command help, errors, warnings, prompts, policy descriptions, and runtime status messages.

**Important symbols/configuration**
- PO header metadata is significant:
  - `Project-Id-Version: flatpak main`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2026-01-21`
  - `Language: pt_BR`, `charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Extensive `#:` source references connect strings to many codepaths (`app/*.c`, `common/*.c`, `portal/*.c`, `system-helper/*.policy.in`).
- `#, c-format` entries require placeholder fidelity (`%s`, `%d`, `%u`, etc.).
- Contains `#, fuzzy` markers and some empty `msgstr` entries (not fully translated).
- Contains many obsolete historical entries marked with `#~`.

**Dependencies**
- GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and Flatpak’s translation build pipeline.
- Tight dependency on upstream source string stability; changed English strings can invalidate translations or make them fuzzy.
- Depends on translator workflow metadata (`Last-Translator`, language team, generator).

**Integration role**
- Central localization layer for Portuguese UX across:
  - app lifecycle commands (`install`, `update`, `run`, `uninstall`)
  - build/export/sign/repo maintenance flows
  - remote/repository/authentication handling
  - permission/document portal interactions
  - system-helper polkit action prompts
- Impacts both interactive CLI guidance and failure diagnostics.

**Risks**
- Fuzzy/untranslated entries can leak English into pt_BR runtime output.
- Terminology inconsistency risk across domains (runtime/ref/branch/deploy/cache/auth).
- High risk of format-string breakage if `%` placeholders are altered.
- Potential grammar/semantic drift in old translated strings as upstream behavior evolves.
- Obsolete `#~` entries increase maintenance noise during review/merge.

**Study notes**
- This file is also a feature-surface index for Flatpak: scanning msgids reveals nearly all user-visible command families and error paths.
- Good audit focus areas:
  - all `#, fuzzy` and blank `msgstr`
  - all `c-format` entries
  - security-/policy-related prompts in `system-helper/*.policy.in`
  - recently added options (notably FD/path sandbox override strings) for translation completeness.

