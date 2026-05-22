# Research: sources/arch-packaging/archinstall/archinstall/locales/ru/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog for Russian (`ru`) translations used by `archinstall` at runtime. This binary is loaded by Python `gettext.translation('base', localedir=..., languages=(abbr, lang))` through `archinstall/lib/translationhandler.py`.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ru/LC_MESSAGES/base.mo`
- File size: `71270` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog entries: `517 messages` (from `msgunfmt`/`file` inspection)
- SHA-256: `5223bebf7ae1117c503659af43711ecfd64e347676916f91ce5d2b6a50d307be`
- Generation flow context: produced from sibling `base.po` via `locales/locales_generator.sh` (`msgfmt -o "${path}/base.mo" "${file}"`).

## Important Symbols / Config Characteristics
- Domain name is `base` (must match `gettext.translation('base', ...)`).
- Includes gettext header metadata (language `ru`, plural rules for Russian, generator Poedit).
- Contains runtime UI strings, including newer compositor prompts (e.g., Hyprland/Sway access text present in decoded catalog).

## Dependencies
- Runtime consumer: `archinstall/lib/translationhandler.py`.
- Build dependency: GNU gettext tooling (`msgfmt`, `msgunfmt`, `msgmerge`, `xgettext`) via `locales/locales_generator.sh`.
- Structural dependency: directory naming convention `locales/<lang>/LC_MESSAGES/base.mo`.

## Integration Role
- Used directly at install runtime after language activation (`language.translation.install()`), feeding `tr()` string resolution across TUI/menu/install subsystems.
- Translation coverage percentage displayed in language selection is computed from loaded catalog size; this file contributes to that computed value for `ru`.

## Risks
- Binary drift risk: if `base.po` changes but `base.mo` is not regenerated, runtime text differs from source translation edits.
- Catalog mismatch risk: if `.pot` evolves and `.mo` lags, users see stale or missing Russian strings.
- No manual-edit safety: `.mo` is not human-maintainable; provenance depends on reproducible generator workflow.

## Study Notes
- Decoding the full file (`msgunfmt`) yielded 517 `msgid/msgstr` pairs and confirmed valid parseability.
- This file is consistent with being a generated artifact, not authoritative translation source.
