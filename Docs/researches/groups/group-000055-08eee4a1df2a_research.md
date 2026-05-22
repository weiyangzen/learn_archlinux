# Group Research: group-000055-08eee4a1df2a

## Scope summary
This group covers Korean localization assets for `archinstall` under `LC_MESSAGES`: one editable PO source file and one compiled MO binary artifact.

## Group findings
- Localization is substantial but incomplete in PO (`239 translated`, `157 fuzzy`, `175 untranslated`).
- Runtime MO appears to represent a smaller message set (`240 messages`), which may indicate compile/version lag relative to PO content.
- High-impact installer domains are represented (disk, encryption, boot, networking, profiles, repositories, post-install), so translation quality directly affects installation safety and usability.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ko/LC_MESSAGES/base.po_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/ko/LC_MESSAGES/base.mo_research.md`

## Notes
- Binary-file reporting was done via local metadata/provenance and decompilation-adjacent inspection (`file`, `msgunfmt`) without external sources.
