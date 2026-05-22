# Research: sources/arch-packaging/pacman/lib/libalpm/po/POTFILES.in

## Purpose
`POTFILES.in` lists libalpm C source files scanned for translatable strings when generating the POT template.

## Important symbols/config
- Active entries cover core libalpm areas: add/remove/sync, DB parsing, dependency solving, download, diskspace, hook handling, signing, sandboxing, transaction/util flows.
- Some files are intentionally commented out as non-translatable or utility-only.
- Notable commented typo-like path: `#lib/libaplm/base64.c` (likely harmless because commented, but worth awareness).

## Dependencies
- Consumed by gettext extraction (`xgettext`) through build scripts.
- Depends on i18n marker usage (`_`, `_n`) in listed sources.

## Integration role
- Defines the upstream message surface for every locale catalog in this directory.
- Keeps translation scope explicit and reviewable.

## Risks
- Omitting a translatable source file causes untranslated runtime messages.
- Leaving stale entries can create noisy extraction warnings or dead msgids.

## Study notes
- Includes newer security-related sources (`sandbox_fs.c`, `sandbox_syscalls.c`) so translators receive modern Landlock/seccomp diagnostics.
