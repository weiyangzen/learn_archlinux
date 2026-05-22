# Group Research: group-000128-67da5e781e10

## Scope Summary
This group covers Syslinux boot menu composition for Archiso `releng`: shared menu header/tail fragments, transport-specific boot entry fragments (PXE and BIOS/local), top-level mode selection, and one binary UI asset (`splash.png`). The config set is modular and include-driven, with `syslinux.cfg` dispatching to either PXE or local-system menu trees.

## Cross-File Integration Highlights
- `syslinux.cfg` is the root dispatcher (`whichsys.c32`) and hands off to `archiso_pxe.cfg` or `archiso_sys.cfg`.
- `archiso_pxe.cfg` and `archiso_sys.cfg` both include `archiso_head.cfg` and `archiso_tail.cfg` for shared UX/utilities.
- Boot entry payloads differ by transport:
  - PXE/network: `archiso_pxe-linux.cfg` (NBD/NFS/HTTP + `cms_verify=y`).
  - BIOS/local: `archiso_sys-linux.cfg` (standard + accessibility entry).
- `splash.png` is a shared visual dependency referenced from `archiso_head.cfg`.

## Primary Risk Themes
- Tight coupling to external Syslinux modules (`vesamenu.c32`, `whichsys.c32`, `chain.c32`, `hdt.c32`, etc.).
- Template/placeholder expansion correctness (`%INSTALL_DIR%`, `%ARCH%`, `%ARCHISO_UUID%`) is critical.
- Network transport entries depend on exact server path/export assumptions and verification policy.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_head.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe-linux.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys-linux.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/archiso_tail.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/splash.png_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/releng/syslinux/syslinux.cfg_research.md`
