# Research: sources/base-system/btrfs-progs/mkfs/Makefile

## Purpose
Tiny subdir make wrapper for mkfs components. It delegates build work to the parent btrfs-progs build system and provides local object cleanup.

## Important symbols/config
- `include ../Makefile.inc`: imports shared build variables/rules.
- `all`: runs `$(MAKE) -C .. mkfs.btrfs` instead of compiling locally.
- `clean`: removes `*.o` and `*.o.d` in this folder.

## Dependencies
- Parent directory Makefile targets, especially `mkfs.btrfs`.
- Common make variables (`RM`, flags) from `../Makefile.inc`.

## Integration role
Acts as a compatibility entry point when running make directly inside `mkfs/`; keeps all real orchestration centralized in the parent build graph.

## Risks
- If parent target names change, this wrapper silently becomes stale.
- Minimal clean scope (local objects only), so deeper artifacts rely on parent clean behavior.

## Study notes
- File is intentionally minimal (7 lines), mostly to preserve developer workflow consistency in subdirectories.
