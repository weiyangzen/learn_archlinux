# Research: sources/base-system/bash/po/id.gmo

## File Identity
- Path: `sources/base-system/bash/po/id.gmo`
- Type: GNU gettext machine object (`.gmo`/`.mo`) binary message catalog
- Size: 81,233 bytes
- Permissions: `-rw-r--r--`
- Last modified: 2026-05-22 (local checkout timestamp)

## Purpose
This file is the Indonesian compiled localization catalog for Bash (project string indicates Bash 5.1). At runtime, Bash loads this catalog through gettext/libintl when locale resolves to Indonesian (`id`), mapping source msgids to translated UI/help/error strings.

## Important Symbols / Config Signals
- Binary magic/header indicates little-endian GNU MO format (`de 12 04 95`).
- File metadata reports:
  - Revision: `0.0`
  - Message count: `503`
  - Project-ID-Version string includes `bash 5.1`.
- Locale binding signal is path/name based: `po/id.gmo` corresponds to locale code `id`.

## Dependencies
- Build-time pipeline: source translation file `sources/base-system/bash/po/id.po` compiled into this `.gmo` (typically via GNU gettext tools such as `msgfmt`, driven by `po/Makefile.in.in` and related rules).
- Runtime dependency: Bash NLS integration via gettext/libintl and locale environment (`LANG`, `LC_MESSAGES`, etc.).
- Repository context dependencies in same folder:
  - `LINGUAS` (enabled locale list)
  - `Makevars`, `Makefile.in.in`, `POTFILES.in` (translation build plumbing)
  - `bash.pot` (template catalog)

## Integration Role
`id.gmo` is an output artifact in the i18n chain:
1. English/source strings are extracted to `bash.pot`.
2. Translators maintain `id.po`.
3. Build compiles `id.po` -> `id.gmo`.
4. Install/layout places catalog where gettext can resolve it for Indonesian locale.
5. Bash UI/messages render translated content for Indonesian users.

## Risks / Maintenance Concerns
- Binary artifact drift: `.gmo` can become stale if `id.po` changes without recompilation.
- Merge/review opacity: binary diffs are hard to audit in code review.
- Encoding/format mismatch risk if gettext toolchain versions differ.
- Runtime fallback risk: missing or misplaced install path causes silent fallback to source language.

## Provenance / Binary Inspection Notes
- `file` output confirms GNU message catalog with 503 messages.
- First 96 bytes inspected via `xxd` show expected MO header/table offsets, consistent with valid catalog structure.
- Neighboring `po/` directory contains many `<locale>.gmo`/`<locale>.po` pairs, supporting interpretation that this is standard generated NLS output.

## Study Notes
- For semantic string review, inspect `sources/base-system/bash/po/id.po` (human-readable source) rather than this compiled binary.
- For reproducibility checks, regenerate with pinned gettext tooling and compare deterministic build behavior.
- For packaging/runtime verification, test Bash with Indonesian locale and confirm translated diagnostics/help text are loaded.
