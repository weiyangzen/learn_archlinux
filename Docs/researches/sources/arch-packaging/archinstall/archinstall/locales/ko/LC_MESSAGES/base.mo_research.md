# Research: sources/arch-packaging/archinstall/archinstall/locales/ko/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext message catalog for Korean locale used by `archinstall` at runtime.

## Metadata/provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ko/LC_MESSAGES/base.mo`
- Size: `27224` bytes (manifest and local `wc -c` agree).
- File type: `GNU message catalog (little endian), revision 0.0`.
- Parsed catalog summary from local `file`/`msgunfmt`:
  - Indicates `240 messages` in compiled binary.
  - Header includes `Language: ko`, `Last-Translator: An Jaebeom`, `X-Generator: Poedit 3.1.1`.

## Dependencies
- Runtime-loaded by gettext when `ko` locale is selected in archinstall.
- Built from PO-like source via gettext compilation pipeline (`msgfmt` family).
- Coupled to message keys emitted by archinstall Python code.

## Integration role
- This is the deployable translation artifact consumed during installer execution.
- Enables localized text rendering in terminal menus, prompts, warnings, and flow-control confirmations.

## Risks
- Staleness risk: compiled catalog (`240 messages`) appears materially smaller than current PO source inventory (`572 msgid`), suggesting possible version skew.
- Runtime quality risk: if the MO is older than PO/template, users may see fallback English for missing keys.
- Placeholder integrity risk persists at compile/runtime boundary if source entries drift and binary is not rebuilt from latest PO.

## Study notes
- As a binary artifact, semantic review is limited; provenance and compatibility checks are primary.
- Practical verification path: regenerate MO from PO and compare key count/hash to detect drift.
- Neighboring context (`base.po` in same directory) strongly indicates this file’s source and expected regeneration workflow.
