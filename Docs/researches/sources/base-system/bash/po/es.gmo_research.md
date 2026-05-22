# Research: sources/base-system/bash/po/es.gmo

## Purpose
`es.gmo` is the compiled GNU gettext message catalog for Bash Spanish (`es`) localization. It provides runtime-translated UI/error/help strings for Bash when locale resolution selects Spanish.

## Provenance and File Metadata
- Source path: `sources/base-system/bash/po/es.gmo`
- Output class: Binary localization artifact (`.gmo`), not human-editable source
- Size: `190295` bytes
- Mode: `-rw-r--r--`
- Timestamp (workspace): `May 22 12:13:09 2026`
- Detected type: `GNU message catalog (little endian), revision 0.0, 613 messages`
- Embedded domain/version hint (from `file`): `Project-Id-Version: GNU bash 5.3-rc2`
- SHA-256: `2975e2a6c3a742fec6ddb3a172e164cf8b340569bd4676b9f78472621339a59e`

## Important Symbols / Config Coupling
Because this file is compiled binary catalog data, there are no code-level symbols to audit directly. Its behavior is coupled to gettext and `po` build/install configuration:
- `LINGUAS` includes `es`, enabling catalog generation and distribution.
- `Makefile.in.in` defines `.po -> .gmo` build flow via `GMSGFMT -c --statistics`.
- Runtime install target places catalog as `$(localedir)/es/LC_MESSAGES/$(DOMAIN).mo` (Bash message domain).
- `Makevars` sets gettext extraction/update controls (`DOMAIN`, `XGETTEXT_OPTIONS`, `MSGID_BUGS_ADDRESS`).

## Dependencies
- Build-time: GNU gettext toolchain (`msgfmt`/`gmsgfmt`, `msgmerge`, `xgettext`).
- Source dependency: Spanish translation source `sources/base-system/bash/po/es.po`.
- Upstream msgid corpus: translatable strings listed by `POTFILES.in` across Bash core and builtins.
- Runtime: libc locale selection + gettext lookup of installed `bash.mo` for locale `es`.

## Integration Role in Repository
This file sits under Bash’s upstream `po/` tree alongside other locale catalogs. It is a generated/deliverable i18n artifact that participates in packaging and install layout, not in shell logic implementation. It ensures Spanish-speaking users receive localized diagnostics/prompts/messages while command semantics remain unchanged.

## Risks
- Binary drift risk: if `es.po` changes without regenerating `es.gmo`, runtime translations can be stale.
- Packaging mismatch risk: wrong domain/path install prevents catalog discovery (silent fallback to English).
- Reviewability risk: binary catalogs are opaque in text diffs; provenance/hash tracking is useful.
- Encoding/plural-form regression risk: malformed compilation or incompatible gettext tooling can degrade localized output.

## Study Notes
- For functional translation review, inspect `es.po` rather than this binary catalog.
- For reproducibility checks, compare SHA-256 plus gettext tool version used to compile.
- Nearby `po/` context confirms broad multi-language support and standard GNU gettext integration for Bash.
