# Research: sources/arch-packaging/arch-install-scripts/README.md

## Purpose
Short project overview, dependency list, and license pointer.

## Important Symbols/Config
- Describes project as automation helpers for Arch Linux installation tasks.
- Declared requirements: `coreutils >= 8.15`, `util-linux >= 2.41`, POSIX `awk`, `bash >= 4.1`, `systemd >= 257` (for `arch-chroot -S`), and `asciidoc` for manpages.
- License reference points to `COPYING`.

## Dependencies
- Human-readable entrypoint for maintainers and packagers.

## Integration Role
Top-level orientation document that aligns expected host environment with behavior implemented in scripts and Makefile.

## Risks
- Requirement drift: if scripts adopt newer command options, README version floors can become outdated.

## Study Notes
- Keep synchronized with actual command flags used (e.g., `findmnt`/`systemd-run` feature requirements).
