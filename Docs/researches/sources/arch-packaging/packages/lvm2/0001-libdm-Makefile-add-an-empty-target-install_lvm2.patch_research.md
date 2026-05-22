# Research: sources/arch-packaging/packages/lvm2/0001-libdm-Makefile-add-an-empty-target-install_lvm2.patch

## Purpose
Downstream Arch patch to make `make install_lvm2` succeed in split-package install flow.

## Important Symbols / Config
- Commit header references upstream-ish change id `905ed1e...` with author `Christian Hesse`.
- Patch subject: `libdm/Makefile: add an empty target install_lvm2`.
- File touched: `libdm/Makefile.in`.
- Functional delta: adds empty `install_lvm2:` target after `install_device-mapper: install`.

## Dependencies
Applied in `PKGBUILD prepare()` via `patch -Np1` before build/package stages.

## Integration Role
Prevents build-system target mismatch when Arch packaging calls `make ... install_lvm2` for the `lvm2` split package.

## Risks
- May become obsolete/conflicting if upstream introduces the target or restructures `libdm` make logic.
- Context-line drift across upstream updates can cause patch application failure.

## Study Notes
- Patch is minimal (1 insertion), low behavioral blast radius, packaging-focused rather than runtime-focused.
