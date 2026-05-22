# Research: `sources/base-system/bash/po/ca.gmo`

## Purpose
`ca.gmo` is the compiled GNU gettext message catalog for Bash in Catalan (`ca`). It supplies runtime-localized strings for shell diagnostics, builtins help text, parser/runtime errors, and job/control messages.

## File Provenance and Binary Metadata
- Path: `sources/base-system/bash/po/ca.gmo`
- Type: GNU message catalog (`.gmo` / `.mo`), little-endian, revision 0.0
- Size: 128,568 bytes
- SHA-256: `5cd7b6a86a1578c9e2f542346e1f6e5e415de8c557f58b820f50e98e5d769fbc`
- Header signature (hex): `de12 0495` (GNU MO magic)
- Catalog cardinality reported by `file`: 534 messages

## Important Symbols / Config Signals
Decoded with `msgunfmt` (binary-to-text catalog extraction):
- `Project-Id-Version: bash-5.2-rc1`
- `PO-Revision-Date: 2022-07-06 20:08+0200`
- `Last-Translator: Ernest Adrogué Calveras <eadrogue@gmx.net>`
- `Language-Team: Catalan <ca@dodds.net>`
- `Language: ca`
- `Plural-Forms: nplurals=2; plural=(n != 1)`

Observed message domains include:
- option/argument validation (`invalid option`, `option requires an argument`)
- shell/builtin identity and help text (`is a shell builtin`, `is a shell keyword`)
- array/reference semantics (`cannot convert associative to indexed array`, `readonly variable`)
- filesystem/process/runtime errors (`is a directory`, `pid ... is not a child of this shell`)

## Dependencies
- GNU gettext toolchain for build/maintenance (`msgfmt`/`gmsgfmt`, `msgmerge`, `msgunfmt`).
- Bash NLS install path conventions (`$(localedir)/<lang>/LC_MESSAGES/$(DOMAIN).mo`).
- Locale activation at runtime (`LANG`/`LC_MESSAGES`) to select this catalog.

## Integration Role in Repository
- Located in `sources/base-system/bash/po/`, alongside other locale catalogs and `.po` sources.
- `LINGUAS` includes `ca`, so Catalan is part of the expected language set.
- `Makefile.in.in` defines `.po -> .gmo` generation and installs each catalog as `$(DOMAIN).mo` under locale-specific `LC_MESSAGES` directories.
- This file is a generated/localization artifact that ships user-facing translated strings for Bash on localized systems.

## Risks and Maintenance Notes
- Drift risk: compiled `.gmo` may lag source `.po` or upstream `bash.pot`, causing stale/missing translations.
- Runtime UX risk: placeholder or quoting mismatches in translated strings can degrade diagnostics/help clarity.
- Tooling warning signal: `msgunfmt` emits warnings about `\a` and `\r` escape usage in messages; likely intentional in Bash output paths, but worth periodic validation.
- Merge/update risk: plural or grammar mistakes can surface only in specific code paths/locales and are hard to catch without locale-aware tests.

## Study Notes
- Binary file is not directly human-readable; practical inspection path is `msgunfmt` + metadata tooling.
- Extracted catalog had 3,746 lines and 534 `msgid` entries, indicating broad coverage across Bash subsystems.
- Nearby `po/README` notes a GNU sed requirement for parts of the localization maintenance flow.
