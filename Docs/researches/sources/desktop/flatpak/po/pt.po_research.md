# Research: sources/desktop/flatpak/po/pt.po

Source group: `group-009692-6dda28fed00a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/pt.po`

**Purpose**
- Portuguese localization catalog for Flatpak CLI/UI strings, mapping `msgid` (English source) to `msgstr` (Portuguese).
- Covers command help, errors, warnings, transaction prompts, policy descriptions, and runtime/repo operations across Flatpak components.

**Important symbols/configuration**
- Header metadata:
  - `Project-Id-Version: flatpak main`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2022-05-20` (translation timestamp is much older than template timestamp)
  - `Language: pt`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- `#, c-format` entries require strict placeholder preservation (`%s`, `%d`, `%u`, etc.).
- `#, fuzzy` marks uncertain/outdated translations needing review.
- Empty `msgstr ""` entries indicate untranslated strings.
- Source references (`#:`) link each string to C files (for example `app/flatpak-builtins-*.c`, `common/*.c`, `portal/*.c`, `system-helper/*.policy.in`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and Flatpak i18n build integration.
- Runtime consumers are Flatpak binaries/modules that call gettext in referenced C sources.
- Depends on source template (`.pot`) churn from Flatpak command and policy text updates.

**Integration role**
- Directly controls Portuguese output in:
  - CLI command help/usage and diagnostics.
  - Transaction and policykit prompts.
  - Portal/self-update messaging.
- Acts as the localization interface layer between upstream C string definitions and end-user CLI UX.

**Risks**
- Clear staleness gap: `.pot` is from 2026 while `PO-Revision-Date` is 2022, so many new/changed strings are likely untranslated or fuzzy.
- High fuzzy density and blank translations can degrade quality or fallback to English.
- Terminology inconsistency risk (mixed style such as `aplicação`/`app`, casing like `Url`/`URL`, and varied technical wording).
- Formatting break risk in `c-format` messages if placeholders/order are altered.
- Potential locale ambiguity: `Language: pt` without explicit regional variant may blur pt-PT vs pt-BR style choices.

**Study notes**
- Prioritize triage of:
  - All `#, fuzzy` entries.
  - All empty `msgstr`.
  - Security/permission/authentication prompts and destructive-action confirmations.
- Validate with `msgfmt --check --check-format` to catch format and syntax issues.
- Consider glossary normalization for recurring terms (`runtime`, `branch/ramo`, `remote/remoto`, `commit`, `summary`).
- Re-run merge workflow against current `.pot` before final linguistic review to reduce drift.

