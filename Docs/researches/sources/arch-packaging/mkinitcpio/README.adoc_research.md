# Research: sources/arch-packaging/mkinitcpio/README.adoc

## Purpose
Top-level project overview, dependency summary, contributing entrypoints, and docs pointers.

## Important symbols/config
- Defines mandatory runtime dependencies (busybox static binary in `/usr/lib/initcpio/busybox`, kmod, util-linux, libarchive, GNU tools, gzip/zstd).
- Optional and build-time dependencies include systemd, compressor tools, meson, Asciidoctor/a2x, bats, shellcheck.
- Points to man pages (`mkinitcpio(8)`, `lsinitcpio(1)`, `mkinitcpio.conf(5)`) and ArchWiki.

## Dependencies
- Mirrors package/build/test metadata from `PKGBUILD` and `meson` config.

## Integration role
- Onboarding document connecting users and contributors to canonical workflows.

## Risks
- Dependency details can lag if not updated with code/build transitions.

## Study notes
- Concise but accurate map of runtime expectations for early userspace tooling.
