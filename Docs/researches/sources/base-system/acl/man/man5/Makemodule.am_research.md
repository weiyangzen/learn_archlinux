# Research: sources/base-system/acl/man/man5/Makemodule.am

## Purpose
Tiny Automake fragment that registers the ACL section-5 manual page for distribution/install in the ACL project build.

## Important symbols/config
- `dist_man_MANS += \`
- `man/man5/acl.5`

This appends `acl.5` to the distributed manpage set, ensuring the file is included in `make dist` artifacts and manpage installation targets.

## Dependencies
- Automake variable conventions (`dist_man_MANS`).
- Relative manpage path layout under `man/man5/`.

## Integration role
- Build-system glue between source documentation and package output.
- Connects the substantive ACL manual (`acl.5`) to generated tarballs and installed documentation sets.

## Risks
- If path changes without updating this file, the manual can silently drop from distribution/install outputs.
- Minimal content means low complexity but also low discoverability; maintainers can overlook this file during refactors.

## Study notes
- This file is intentionally minimal; all policy/behavior documentation is in `acl.5`.
- In doc audit workflows, verify this entry still matches on-disk manpage location.
