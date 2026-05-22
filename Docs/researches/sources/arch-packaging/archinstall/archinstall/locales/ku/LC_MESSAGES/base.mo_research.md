# Research: sources/arch-packaging/archinstall/archinstall/locales/ku/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Archinstall Kurdish (`ku`) UI/CLI localization. This is the runtime artifact consumed by gettext at execution time.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ku/LC_MESSAGES/base.mo`
- Size: `58021` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog cardinality (from `file`): `558 messages`
- MD5: `d9824f79826f2a134afc5abbc0bc44b7`
- Header bytes (`xxd -l 64`) show standard MO magic (`de 12 04 95`) and offset tables.

## Important Symbols / Config Surface
- Contains localized message pairs keyed by English `msgid` text and loaded by domain `base` under locale `ku`.
- Header fields embedded in catalog include:
  - `Language: ku`
  - `Language-Team: Cyaxares`
  - `X-Generator: Poedit 3.8`
- Includes formatter-sensitive strings used by Archinstall (`{}` and named brace fields), indicating dependence on Python-format-safe translations.

## Dependencies
- Upstream source dependency: generated from sibling [`base.po`](./base.po) during localization build.
- Runtime dependency: GNU gettext loading in Python/Archinstall locale resolution (`locales/<lang>/LC_MESSAGES/base.mo`).
- Tooling dependency for generation/validation: `msgfmt` / gettext toolchain.

## Integration Role
- Production lookup table for translated prompts, errors, and menu labels across Archinstall flows:
  - disk partitioning/encryption/LVM
  - network setup
  - profile/package selection
  - bootloader and post-install prompts
  - newer features (U2F, Wi-Fi prompts, removable boot path, KDE flavor selection)
- Serves as the runtime contract between UI text IDs in code and Kurdish end-user output.

## Risks
- Catalog can diverge from `base.po` if not regenerated after source translation edits.
- Format-string mismatch risk remains high in compiled catalogs because runtime interpolation errors are only discovered when exercised.
- `msgunfmt` emitted a warning about `\r` escape presence in localized text, suggesting potential newline/formatting inconsistency in at least one message.
- Fuzzy/untranslated content in source `.po` can propagate into partial localization experience in runtime catalogs.

## Study Notes
- Binary cannot be semantically reviewed directly end-to-end; provenance was verified via `file`, `xxd`, `msgunfmt`, checksums, and sibling `.po` inspection.
- Spot decompilation confirms this `.mo` includes current-generation strings (e.g., Hyprland/Sway seat-access prompts and parallel download messaging), indicating it tracks relatively recent Archinstall text surfaces.
