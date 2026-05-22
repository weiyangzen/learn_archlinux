# Research: sources/arch-packaging/archinstall/archinstall/locales/nl/LC_MESSAGES/base.po

## Purpose
Dutch gettext source catalog for `archinstall` user-facing text. This file is the authoritative editable localization source from which `base.mo` is compiled.

## Important Symbols / Config
- Header config:
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Last-Translator: Heimen Stoffels <vistausss@fastmail.com>`
  - `X-Generator: Poedit 3.0.1`
- Format tokens used across strings: positional/brace placeholders such as `{}`, `{max_downloads}`, and python-brace-format-marked entries.
- Scope includes installer UX domains: bootloader selection, partitioning, encryption (LUKS/LVM/HSM), network/wifi, profiles, mirrors, package selection, localization, and post-install actions.
- Statistical snapshot from local parsing/tooling:
  - `572` `msgid` entries
  - `572` `msgstr` entries
  - `173` fuzzy markers detected
  - `188` empty `msgstr` entries detected
  - `msgfmt --statistics`: `230 translated`, `172 fuzzy`, `169 untranslated`

## Dependencies
- Consumed by gettext toolchain (`msgfmt`) to generate runtime `base.mo`.
- Depends on stable source English msgids in archinstall code/templates; msgid changes invalidate existing translations.
- Validation dependency: Python/gettext formatting compatibility for brace placeholders.

## Integration Role
- Central localization input for Dutch runtime language.
- Enables consistent translation coverage across installer menus, prompts, warnings, and help text.
- Feeds packaging/runtime by compiling into `locales/nl/LC_MESSAGES/base.mo`.

## Risks
- Significant untranslated/fuzzy volume increases mixed-language UX and ambiguity in critical install steps.
- Fuzzy carryover may preserve outdated semantics after upstream msgid changes.
- Placeholder drift risk (missing/reordered `{}` variables) can cause formatting errors at runtime.
- A few strings appear machine-inconsistent (e.g., repository actions translated with user-management verbs), suggesting targeted review is needed for correctness.

## Study Notes
- Prioritize review of fuzzy + empty entries in high-impact flows: disk encryption/partitioning, network, bootloader, and credentials.
- Add QA checks for placeholder parity (`msgid` vs `msgstr`) before release compilation.
- Re-run `msgfmt --statistics` after updates and ensure regenerated `base.mo` is committed with source changes.
