# Research: sources/arch-packaging/archinstall/archinstall/locales/pt_BR/LC_MESSAGES/base.po

## Purpose
Authoritative editable Brazilian Portuguese translation catalog for `archinstall` gettext domain `base`. Translators update this file; build tooling merges it with templates and compiles `base.mo` for runtime use.

## Important Symbols / Config
- Header metadata:
- `Language: pt_BR`
- `PO-Revision-Date: 2026-02-10 09:26-0300`
- `Plural-Forms: nplurals=2; plural=(n > 1);`
- `X-Generator: Poedit 3.8`
- Catalog scale and structure:
- Size: `65281` bytes, `2207` lines
- `msgid` entries: `668`
- `msgstr` entries: `668`
- `fuzzy` entries: `25`
- untranslated entries: `0`
- `python-brace-format` tagged entries: `28`
- Validation: `msgfmt --check-format --check-header` passes.

## Dependencies
- Upstream source strings extracted from Python `tr(...)` calls and template data.
- Merge/generation workflow: `sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh` (`xgettext`, `msgmerge`, `msgfmt`).
- Runtime linkage: compiled sibling `base.mo` loaded by `archinstall/lib/translationhandler.py` via gettext domain `base`.

## Integration Role
- Provides pt_BR UX text for nearly all interactive installer surfaces: language/locale selection, partitioning/LUKS/LVM prompts, networking, mirrors/repositories, profile/greeter choices, package selection, U2F/passwordless auth, Wi-Fi onboarding, and completion actions.
- Acts as the human-reviewable i18n source of truth; changes here are what translators maintain and reviewers audit.

## Risks
- Fuzzy translation debt (`25` entries) can leave semantically stale strings after upstream text changes.
- Placeholder safety risk for brace-formatted strings (`{}`, `{max_downloads}`, etc.); format placeholders must stay structurally aligned with `msgid`.
- Consistency risk from duplicated/near-duplicated prompts and historical variants (e.g., older/newer network manager wording, repeated time-sync wording) causing tone/style drift.
- Quality nits observed in-file (typos/wording like `respository`, occasional grammar inconsistencies) may reduce polish despite technical validity.

## Study Notes
- Full file was read end-to-end in segmented passes to avoid truncation.
- Content shows active maintenance into 2026 with modern Archinstall flows included (removable EFI install mode, seat-access dialogs, U2F, snapshot options).
- Operationally, this file should be edited first; `.mo` should be treated as generated output and regenerated after updates.
