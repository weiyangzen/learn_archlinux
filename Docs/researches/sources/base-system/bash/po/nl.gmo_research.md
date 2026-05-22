# Research: `sources/base-system/bash/po/nl.gmo`

## Purpose
`nl.gmo` is the compiled Dutch (`nl`) GNU gettext message catalog for Bash localization. It provides runtime-translated UI/error/help strings for Bash when locale resolution selects Dutch.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/nl.gmo`
- Type: GNU message catalog (little endian), revision 0.0
- Size: `187,509` bytes
- Message count: `613` entries (per `file` identification)
- Modified in workspace snapshot: `May 22 12:13:09 2026`
- Permissions: `-rw-r--r--`
- SHA-256: `302272c10f6ab91e05dbafa6e341716014e62566873109fa5aa2382d94a5e663`
- MD5: `62cbd6ef4d96a370b88590644e929473`
- Magic/header bytes (first 64): starts with `de 12 04 95` (GNU MO signature)

## Important Symbols / Config Linkage
- Language key is `nl`, and `nl` is present in `sources/base-system/bash/po/LINGUAS`.
- Build rule in `sources/base-system/bash/po/Makefile.in.in` compiles `*.po -> *.gmo` using `$(GMSGFMT) -c --statistics`.
- Install rule maps `*.gmo` to runtime `$(DOMAIN).mo` under locale directories (`$(localedir)/<lang>/LC_MESSAGES/`).
- Domain is Bash’s gettext domain (`bash`), so this catalog is loaded by gettext lookup for that domain.

## Dependencies
- Generated from `sources/base-system/bash/po/nl.po` by GNU gettext tooling (`msgfmt` via `GMSGFMT`).
- Consumed by Bash NLS/gettext at runtime when `USE_NLS` is enabled and Dutch locale is active.
- Build/install logic depends on automake gettext scaffolding in `po/Makefile.in.in` and `LINGUAS` selection.

## Integration Role
- Sits in the localization artifact layer, not source logic.
- Participates in package build outputs and installation payload for Dutch translations.
- Aligns with sibling locale catalogs in `sources/base-system/bash/po/*.gmo`, forming the multi-language Bash translation set.

## Risks
- Binary artifact drift: committed `.gmo` may diverge from `.po` source if not regenerated consistently.
- Toolchain variance: different gettext versions can alter binary layout/statistics even with equivalent text content.
- Runtime fallback risk: incomplete/invalid entries can cause English fallback or inconsistent localized messaging.
- Merge/review opacity: binary diffs are hard to inspect in code review compared to `.po` sources.

## Study Notes
- This file is binary and not human-readable for semantic review in raw form; verification relies on metadata plus adjacent gettext build files.
- If deeper validation is needed, preferred follow-up is deterministic regeneration from `nl.po` and diff/hash comparison under pinned gettext version.
