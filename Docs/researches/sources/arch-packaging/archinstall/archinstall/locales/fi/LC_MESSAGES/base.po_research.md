# Research: sources/arch-packaging/archinstall/archinstall/locales/fi/LC_MESSAGES/base.po

## Purpose
Primary Finnish gettext source catalog for `archinstall` base interface strings. Maintains translator-editable mappings from English `msgid` to Finnish `msgstr` for installer prompts and workflow text.

## Important Symbols / Config
- Header configuration:
  - `Language: fi`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 2.3`
- Structural metrics (local scan):
  - `687` total `msgid` entries.
  - `32` `#, python-brace-format` flags (format-sensitive strings).
  - `13` `# unsure` translator uncertainty markers.
  - `0` `msgid_plural` entries in this file revision.
- Contains installer-domain text for:
  - disk/partition/LUKS/LVM flows,
  - network setup,
  - profiles/greeters,
  - package/mirror/repository configuration,
  - post-install prompts and help/navigation hints.

## Dependencies
- Source for compiling `base.mo` in same locale directory.
- Depends on stable upstream English `msgid` values; changes to code strings can invalidate translations.
- Runtime dependency is gettext lookup in `archinstall` UI paths.

## Integration Role
- Central i18n asset for Finnish user experience in installation wizard and TUI interactions.
- Couples strongly with UI prompt semantics and Python format placeholders used by runtime code.
- Packaging includes both `.po` (source) and `.mo` (compiled) for maintainability + execution.

## Risks
- Placeholder fidelity risk in formatted entries (`{}`, named braces): mistranslation can break runtime formatting.
- Consistency quality risk: several entries show awkward/incorrect Finnish or typos (e.g., mixed terms, spelling drift, duplicated/variant phrasing).
- Maintenance drift risk: legacy/internal tokens appear untranslated semantically (e.g., `profiles_bck`, `default_profiles`) and can leak implementation details to end users.
- Uncertainty markers (`# unsure`) indicate translation confidence gaps in user-facing critical prompts.

## Study Notes
- Prioritize QA on security/installation-critical prompts (encryption, partition wipe, bootloader, credentials).
- Validate all `python-brace-format` entries against source placeholders before release.
- Resolve `# unsure` lines and unify terminology (filesystem, bootloader, network, profile vocabulary) for a consistent Finnish UX.
