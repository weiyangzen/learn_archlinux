# Research: sources/base-system/bash/po/pt.gmo

## File classification
- Path: `sources/base-system/bash/po/pt.gmo`
- Readability: Binary (not human-maintainable source text)
- Type: GNU gettext message catalog (`.gmo` / compiled `.mo`-style catalog), little-endian
- Size: `186579` bytes
- Modified time: `May 22 12:13:09 2026`
- Hashes:
  - SHA-256: `ce78e2981523565a801004a0c327877d60009b7cf61475098933d0d3728be19f`
  - MD5: `4d3d9f0c7632a5597e6ee30e819ea960`

## Purpose
`pt.gmo` is the compiled Portuguese locale catalog for Bash diagnostics and translatable UI/runtime strings. It is a build/install artifact consumed at runtime by gettext, not edited directly by developers.

## Important symbols/config observed
- Catalog metadata (from binary header inspection):
  - GNU message catalog revision `0.0`
  - `613` messages
  - Project-Id-Version indicates Bash `5.3-rc2`
- Neighboring `po/LINGUAS` includes `pt`, confirming this locale is part of the configured translation set.
- `po/Makefile.in.in` rules compile `*.po -> *.gmo` with `$(GMSGFMT) -c --statistics` and install catalogs to locale directories as `$(DOMAIN).mo`.

## Dependencies and generation pipeline
- Source dependency: `sources/base-system/bash/po/pt.po` (human-editable translations).
- Toolchain dependency: GNU gettext tools (`msgfmt`/`gmsgfmt`, `msgmerge`, `xgettext`) driven by `po/Makefile.in.in` and `po/Makevars`.
- Runtime dependency: Bash internationalization path (`bindtextdomain`/`gettext` flow) loads locale catalogs from `${localedir}/pt/LC_MESSAGES/`.

## Integration role in repository
- Fits into Bash's `po/` translation subsystem alongside other locale catalogs.
- Produced during localization build steps; installed as the message domain file for Portuguese users.
- Connected to translatable string inventory from `po/POTFILES.in` (core shell and builtins C sources), then compiled from `pt.po`.

## Risks and maintenance concerns
- Binary artifact risk: direct diffs are opaque; review should track corresponding `pt.po` changes and reproducible rebuilds.
- Drift risk: if `bash.pot` updates but `pt.po` is not refreshed, runtime Portuguese messages may be stale or partially untranslated.
- Tool/version sensitivity: gettext version differences can change binary layout/order, causing noisy diffs without semantic translation changes.
- Encoding/plural-rule correctness depends on upstream `.po` content validation (`msgfmt -c` helps catch hard errors).

## Study notes
- For semantic review, inspect `pt.po` rather than `pt.gmo`.
- For provenance checks in CI, keep catalog hash snapshots tied to gettext/toolchain version.
- This file is expected in source tarball/vendor snapshots, but should be treated as generated localization output in engineering workflows.
