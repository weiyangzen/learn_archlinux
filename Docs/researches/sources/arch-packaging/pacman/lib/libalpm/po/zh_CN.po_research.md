# Research: sources/arch-packaging/pacman/lib/libalpm/po/zh_CN.po

## Purpose
Simplified Chinese (`zh_CN`) gettext catalog for `libalpm` diagnostics and status lines. It localizes package-management transaction messaging across install/upgrade/remove/sync, signature verification, hooks, dependency handling, disk-space checks, and sandbox-restricted download paths.

## Important Symbols / Config
- Header metadata:
  - `Language: zh_CN`
  - `Content-Type: text/plain; charset=UTF-8`
  - `Plural-Forms: nplurals=1; plural=0;`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
- Catalog shape observed:
  - `msgid`: 235
  - `msgstr`: 235
  - `#, fuzzy`: 0
  - `msgid_plural`: 0 in current content
- Format-string integrity: `msgfmt --check-format` passes.

## Dependencies
- Runtime dependency on gettext lookup in pacman/libalpm locale resolution.
- Coupled to source strings emitted from `lib/libalpm` C modules and to translation workflow tooling (e.g., `msgmerge`/Transifex updates).
- Depends on accurate placeholder retention for `%s`/`%d` diagnostics in transactional and security paths.

## Integration Role
- Delivers Chinese-localized operational output for libalpm error and status surfaces.
- Includes complete translation of newer hardening paths (Landlock/seccomp and sandbox user flow), helping localized users diagnose modern sandbox failures.
- Uses positional format placeholders in many entries (`%1$s`, `%2$s`), aiding reorder safety where Chinese grammar diverges from source.

## Risks
- 2 entries currently empty (`msgstr ""`), both in disk-space/mount messaging area:
  - `could not determine cachedir mount point %s`
  - `Partition %s is mounted read only`
  These likely fall back to English and can create mixed-language output during low-space/read-only incidents.
- Translator list contains repeated historical entries; low functional risk but signals metadata maintenance noise.
- Minor wording inconsistencies exist in some older strings (style/terminology drift), which may affect precision in user support contexts.

## Study Notes
- Coverage is otherwise strong, including sandbox, seccomp, and Landlock diagnostics.
- No fuzzy entries and passing format checks indicate technically safe integration despite the two untranslated messages.
- Prioritize filling the two empty disk/mount strings, since they trigger under high-impact failure scenarios.
