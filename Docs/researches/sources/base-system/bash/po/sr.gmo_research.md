# Research: sources/base-system/bash/po/sr.gmo

## Purpose
`sr.gmo` is the compiled GNU gettext message catalog for Serbian (`sr`) used by Bash internationalization. It provides runtime translations for user-facing Bash strings (errors, prompts, diagnostics, and help-related text) when locale resolution selects Serbian.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/sr.gmo`
- Size: `241651` bytes
- File type: `GNU message catalog (little endian)`
- Catalog revision: `0.0`
- Message count: `613`
- Embedded header clue from `file(1)`: `Project-Id-Version: bash-5.3-rc2`
- Last modified in workspace snapshot: `May 22 12:13:09 2026`
- Readability: binary artifact; not human-maintained directly (generated from `sr.po` via gettext tooling).

## Important Symbols / Config Signals
- Locale tag implied by filename: `sr`.
- Domain format: standard `.gmo` message object consumed by gettext/libintl loaders.
- Build-neighbor signals in same directory:
- `sr.po` (source translation text)
- `LINGUAS` (enabled language list)
- `bash.pot` (template)
- `Makefile.in.in`, `Makevars`, `POTFILES.in` (gettext generation/update wiring)

## Dependencies
- Upstream source dependency: `sources/base-system/bash/po/sr.po`.
- Toolchain dependency: GNU gettext utilities (e.g., `msgfmt`) during catalog compilation.
- Runtime dependency: Bash i18n hooks (`gettext`/`libintl`) and locale environment (`LANG`/`LC_MESSAGES`).

## Integration Role
- This binary is part of Bash’s NLS payload in `po/` and is loaded at runtime through gettext domain lookup.
- It integrates with Bash’s broader i18n build pipeline (configured from `configure`/`Makefile` and `po` build templates) and complements other language catalogs (`*.gmo`) in the same directory.

## Risks
- Drift risk: if `sr.po` changes without regenerating `sr.gmo`, runtime translations become stale.
- Packaging risk: omitting this file (or installing to wrong locale path) silently falls back to untranslated/English strings.
- Encoding/compatibility risk: corrupted `.gmo` binary can cause missing-string behavior for Serbian locales.
- Traceability risk: binary-only review is opaque; textual auditing should target `sr.po`.

## Study Notes
- For content-level translation QA, inspect `sources/base-system/bash/po/sr.po` rather than `.gmo`.
- For rebuild reproducibility checks, validate gettext tool versions and deterministic build settings.
- Catalog appears substantial (`613` entries), suggesting broad coverage of Bash UI/diagnostic surface.
