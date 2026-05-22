# Research: sources/base-system/bash/po/ka.gmo

## Purpose
Compiled GNU gettext message catalog (`.gmo`) for Bash Georgian (`ka`) localization. This is the runtime artifact consumed by gettext/libintl when Bash emits translated diagnostics/help text.

## File metadata and provenance
- Path: `sources/base-system/bash/po/ka.gmo`
- Size: `50,697` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog header (from `file`): `408 messages`, `Project-Id-Version: bash-5.3-rc2`
- Decompiled snapshot (`msgunfmt`) line count: `1271`
- Decompiled entry counts:
  - `msgid`: `408`
  - `msgstr`: `407`
  - Empty `msgstr`: `11`

## Important symbols/config
- Encodes gettext keys (`msgid`) and Georgian translations (`msgstr`) for Bash strings.
- Carries catalog metadata in header entry:
  - `Project-Id-Version: bash-5.3-rc2`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`

## Dependencies
- Build-time: generated from PO sources via gettext tooling (`msgfmt`).
- Runtime: loaded by Bash through libc/gettext localization path resolution (`LANG/LC_MESSAGES`).

## Integration role
- Acts as deployable localization payload in the Bash package under `po/`.
- Complements the editable source catalog (`ka.po`); this binary is what downstream package installs/use at runtime.

## Risks
- Binary drift risk: `.gmo` can lag `.po` if `msgfmt` not regenerated during release.
- Hard-to-review artifact: direct diffing is low-signal; requires `msgunfmt` or tooling for human review.
- Partial coverage risk remains (11 empty translations in compiled catalog decompilation output).

## Study notes
- `ka.gmo` appears materially aligned with the same localization family as `ka.po` (same project version/language metadata).
- For auditing changes, recommended workflow is: review `ka.po` -> compile with `msgfmt` -> verify with `msgfmt --statistics` and/or `msgunfmt` roundtrip.
