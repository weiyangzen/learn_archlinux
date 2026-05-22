# Research: sources/arch-packaging/pacman/scripts/po/pl.po

## Purpose
Polish (`pl`) GNU gettext translation catalog for pacman scripting surface (`makepkg`, `repo-add`, `pacman-key`, and libmakepkg helper modules).

## Important symbols/config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Language: pl`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - Plural rule (4 forms) encoded in `Plural-Forms` expression.
- Full-file metrics:
  - `359 translated`, `18 untranslated` messages (`msgfmt --statistics`)
  - `378` `msgid` entries, `202` `sh-printf-format` entries, `2` pluralized entries
  - `69` referenced source files
- Remaining untranslated items include:
  - one package-group overwrite status string
  - selected key management strings
  - lock retry and several strict validation/lint messages

## Dependencies
- Template-coupled to `pacman-scripts.pot` and gettext merge process.
- Runtime lookup by pacman shell scripts uses these mappings for Polish-facing output.
- Placeholder integrity is constrained by `sh-printf-format` semantics.

## Integration role
Provides Polish localization for operational and error messages across package build/signature/repo maintenance workflows. Influences CLI comprehensibility and support burden in Polish environments.

## Risks
- `18` untranslated entries still trigger English fallback.
- Complex Polish plural forms increase risk of incorrect plural branch coverage when new pluralized messages are introduced.
- Long-lived multi-author translation history may cause terminology drift across script families.

## Study notes
- `msgfmt -c` validation passes; format strings are currently structurally valid.
- Coverage is stronger than Dutch but still not fully complete for edge-case messages.
