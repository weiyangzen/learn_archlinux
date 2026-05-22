# Research: sources/base-system/btrfs-progs/convert/Makefile

## Purpose
Thin subdirectory make wrapper for the `convert/` component. It delegates actual build logic to parent makefiles and provides local cleanup of object artifacts.

## Important Symbols / Config
- `include ../Makefile.inc`: imports shared build variables/rules.
- `all`: runs `$(MAKE) -C .. btrfs-convert` (target defined one level up).
- `clean`: removes `*.o` and `*.o.d` in this directory.

## Dependencies
- Parent `btrfs-progs` build system (`../Makefile.inc`, parent target `btrfs-convert`).
- Standard `make` variables (`RM`, `MAKE`).

## Integration Role
Acts as directory-level entrypoint so `convert/` can be built/cleaned from inside the subdir while still relying on centralized build orchestration.

## Risks
- Minimal standalone logic; failures mostly come from parent make config or missing upper-level target names.

## Study Notes
- Behavior is intentionally minimal; real compilation linkage is outside this file.
