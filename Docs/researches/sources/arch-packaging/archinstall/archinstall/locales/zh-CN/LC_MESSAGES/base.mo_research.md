# Research: sources/arch-packaging/archinstall/archinstall/locales/zh-CN/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Archinstall Simplified Chinese (`zh-CN`) UI/runtime messages. This is the runtime artifact consumed by `gettext`, not the authoring source.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/zh-CN/LC_MESSAGES/base.mo`
- Size: `47,960` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog count (from tooling): `505` compiled messages
- SHA-256: `2375c97679a588b6930f7dbbcd6f014f7355007794f6d44912e8f3895c16d380`
- Binary signature: starts with `de 12 04 95` (GNU MO magic in little-endian form)

## Important Symbols / Config Characteristics
- Domain is effectively `base` (loaded via `gettext.translation('base', ...)` in Archinstall code).
- Includes metadata header fields from PO source (translator, language, charset, generator).
- Stores only compiled translation entries; fuzzy/not-accepted PO changes are not guaranteed to appear.

## Dependencies
- Build-time: GNU gettext tooling (`msgfmt`) via `archinstall/locales/locales_generator.sh`.
- Runtime: Python `gettext` and Archinstall `TranslationHandler`.

## Integration Role
- Loaded by `archinstall/lib/translationhandler.py` through:
  - `gettext.translation('base', localedir=<archinstall/locales>, languages=(abbr, lang))`
- Activated via `translation.install()`, which wires translated strings into `builtins._` for UI and script prompts.
- Used broadly across installer menus/components where `tr(...)` strings are presented.

## Risks
- Drift risk: if `base.po` changes but `base.mo` is not regenerated, runtime translations will lag source edits.
- Fuzzy-entry exclusion: recently added fuzzy PO entries are absent from this compiled MO (observed for credentials/repository-tail strings), so users may see fallback English for those paths.
- Runtime readability risk remains if console font lacks CJK support (translation exists but may not render correctly on some consoles).

## Study Notes
- `msgunfmt` confirms expected Chinese catalog content and header provenance.
- MO message count (`505`) is lower than PO `msgid` count due metadata/compilation behavior and filtered fuzzy evolution.
