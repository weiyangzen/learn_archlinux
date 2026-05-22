# Research: sources/base-system/bash/po/hr.gmo

## File identity and provenance
- Path: `sources/base-system/bash/po/hr.gmo`
- Type: GNU gettext machine object catalog (`.gmo` / `.mo`), little-endian, revision 0.0
- Size: `184243` bytes
- Permissions: `-rw-r--r--`
- Modified: `May 22 12:13:09 2026`
- SHA-256: `81d6a15bf4c9ec83f147e13b55786e138898d6606d60bd4044849779d1296437`

## Purpose
- Compiled Croatian (`hr`) localization catalog used by Bash runtime internationalization.
- Provides translated strings for shell diagnostics, builtin help text, parser/runtime errors, and UI text surfaced by Bash when locale resolves to Croatian.

## Important symbols/config observed
- Catalog metadata (decoded via `msgunfmt`) includes:
  - `Project-Id-Version: bash-5.3-rc2`
  - `Language: hr`
  - `Content-Type: text/plain; charset=UTF-8`
  - Croatian plural rule: `nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- `file` inspection reports `613 messages`.
- Sample decoded message domains indicate broad shell coverage (`malloc` assertions, job control, option parsing, assignment errors, builtin classification strings).

## Dependencies
- Upstream source dependency: generated from sibling translation source `sources/base-system/bash/po/hr.po` and template `sources/base-system/bash/po/bash.pot` during localization build.
- Runtime dependency: consumed by Bash via gettext/libintl lookup when locale and message domain resolve to Croatian resources.
- Directory context: colocated with many language catalogs (`*.gmo`) and editable PO files (`*.po`) under `sources/base-system/bash/po`, indicating a standard gettext i18n asset tree.

## Integration role in repository
- Acts as a build/runtime artifact in the Bash source subtree vendored in this repository.
- Not primary authoring surface; translation edits should generally target `hr.po`, then regenerate `.gmo`.
- Supports deterministic language behavior for tests or environments validating localized Bash outputs.

## Risks and maintenance notes
- Binary artifact risk: direct manual editing is unsafe; corruption can silently break localization load.
- Drift risk: `.gmo` can become stale relative to `.po` if regeneration is skipped.
- Test fragility risk: localized message wording changes may break tests that match exact stderr/stdout text.
- Encoding/plural-form correctness is critical; malformed headers can cause incorrect plural selection or mojibake.

## Study notes
- For human review, inspect `hr.po` rather than this binary.
- For validation, use `msgunfmt`/`msgfmt --check` in localization workflow.
- If provenance checks are needed in CI, hash-pin or compare `.po` -> `.gmo` regeneration output for consistency.
