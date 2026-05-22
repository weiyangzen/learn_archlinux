# Research: sources/arch-packaging/packages/iproute2/0001-make-iproute2-fhs-compliant.patch

## Purpose
Downstream patch that adjusts iproute2 install/runtime paths to be more FHS-aligned, separating architecture-independent data from library paths.

## Important Symbols / Config
- Patch metadata:
  - Subject: `make iproute2 fhs compliant`
  - Author: `Christian Hesse`
  - Touches 5 files, `20 insertions, 4 deletions`
- Key behavior changes:
  - Adds `-DDATADIR="$(DATADIR)"` to build `DEFINES`.
  - Installs netem distribution data to `$(DATADIR)/tc` instead of `$(LIBDIR)/tc`.
  - Runtime lookup in `tc/q_netem.c` switches from `get_tc_lib()` to new `get_tc_datadir()`.
  - Adds `get_tc_datadir()` in `tc/tc_util.c` and declaration in `tc/tc_util.h`.
  - Supports `TC_DATA_DIR` env override; default path `DATADIR "/tc/"`.

## Dependencies
Depends on upstream iproute2 source tree structure and Makefile variables (`LIBDIR`, `DATADIR`). Applied during `prepare()` in local `PKGBUILD`.

## Integration Role
Carries Arch-specific packaging behavior to keep data files under `/usr/share` while keeping libraries under `/usr/lib`, and ensures runtime code reads from the matching data location.

## Risks
- Patch may fail to apply on upstream code shifts (hunk drift).
- Downstream divergence increases maintenance overhead across version bumps.
- Runtime failures possible if data files and lookup path fall out of sync.

## Study Notes
- Patch includes a defensive environment override (`TC_DATA_DIR`) useful for debugging and nonstandard deployments.
- This patch is explicitly listed in both `PKGBUILD` and `.SRCINFO`, making it a required build input.
