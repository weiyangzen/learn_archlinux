# Research: sources/desktop/flatpak/po/de.po

Source group: `group-009678-f663cd34babe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/po/de.po`

### Purpose
German (`de`) GNU gettext catalog for Flatpak CLI, daemon/helper, and portal user-facing strings. It localizes command help, diagnostics, warnings/errors, policy prompts, and transactional UX across many modules (`app/*`, `common/*`, `portal/*`, `system-helper/*`).

### Important symbols / configuration
- PO header defines localization behavior and provenance:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2023-11-23` (older than POT)
  - `Language: de`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translation state markers present:
  - `#, fuzzy` entries (needs review/confirmation)
  - Empty `msgstr ""` on some new/changed strings (untranslated)
  - `#~` obsolete entries retained for history/reference
- Source mapping via `#:` links each string to exact C source locations, enabling traceability.

### Dependencies
- Consumed by gettext tooling (`msgfmt`, `xgettext`, merge/update flow with POT).
- Tightly coupled to current source string IDs in referenced Flatpak C files.
- Runtime dependency is Flatpak’s i18n loader (`LC_MESSAGES` locale resolution).

### Integration role
- Directly controls German UX for:
  - CLI command descriptions/options
  - interactive prompts and confirmations
  - security/authentication/polkit wording
  - install/update/uninstall status and failure diagnostics
- Affects both end-user clarity and operator/admin decision quality.

### Risks
- **Staleness risk:** POT is newer than PO revision date; likely drift.
- **Semantic risk:** fuzzy/untranslated entries can fallback to English or wrong wording.
- **High-impact wording risk:** auth/security prompts and policy messages must be precise.
- **Consistency risk:** mixed terminology (`Quelle`/`Gegenstelle`/`Repository`, etc.) can confuse users.
- **Quality hotspots visible in snippet:** occasional awkward or likely incorrect terms/typos.

### Study notes
- Prioritize auditing:
  1. `fuzzy` entries
  2. empty `msgstr`
  3. security/polkit/auth-related messages
  4. transactional prompts (`Proceed?`, destructive actions, EOL/rebase notices)
- Validate with gettext checks (`msgfmt --check`) and compare against current POT/msgids.
- Do terminology normalization pass for core nouns (remote/repo/ref/runtime/branch/commit).

