# Research: sources/arch-packaging/packages/linux-firmware/PKGBUILD

## Purpose
Primary build-and-split script for Arch’s `linux-firmware` packaging. It fetches signed upstream sources, produces AMD microcode image, installs compressed firmware, and partitions content into multiple vendor/device-focused subpackages.

## Important symbols/config
- Core identity: `pkgbase=linux-firmware`, `pkgver=20260519`, `pkgrel=1`, `arch=(any)`.
- Source integrity: signed git tag fetch plus `validpgpkeys` and fixed `b2sums`.
- Build deps: `git`, `parallel`, `python`, `rdfind`.
- Reproducibility controls:
  - `SOURCE_DATE_EPOCH` touch for deterministic microcode file timestamp.
  - two-step `bsdtar` pipeline to normalize cpio metadata.
- Split engine:
  - `_pick()` moves selected paths from monolithic firmware install into per-split staging dirs.
  - `package_linux-firmware-other()` installs all firmware with `install-zst`, then `_pick`s vendor groups out.
  - Post-split dedup with `make ... dedup` (uses `rdfind`).
- Package relationship specifics:
  - Meta package `linux-firmware` depends on core split subsets.
  - Optional firmware families exposed via `optdepends`.
  - `linux-firmware-broadcom` carries compatibility bridge for legacy `linux-firmware-bnx2x` (`provides/conflicts/replaces`).

## Dependencies
- Upstream `linux-firmware` build system targets `install-zst` and `dedup`.
- `bsdtar` availability in build environment.
- Vendor license files in upstream tree (`WHENCE`, `LICEN*`, `LICENSE.*`) for subpackage legal payloads.
- `.SRCINFO` must be regenerated from this file to keep metadata synchronized.

## Integration role
Central orchestrator tying upstream firmware corpus to Arch repo deliverables:
- builds boot-consumable `amd-ucode.img`.
- emits granular firmware packages for selective installs and reduced footprint.
- ensures license artifacts are bundled into each split package.

## Risks
- Pattern-based `_pick` globs are brittle: upstream directory/name changes can silently misclassify or drop firmware.
- Empty `_backports`/`_reverts` arrays are safe now, but future use can add maintenance complexity and patch ordering hazards.
- Dedup and split order is critical; rearrangement could create missing files or duplicate ownership conflicts.
- License install glob drift can create compliance gaps if upstream license file names change.

## Study notes
- Most behavior happens in packaging functions, not `build()`.
- `linux-firmware-other` is the temporary catch-all that gets progressively carved into final split outputs.
- Good validation points after updates: package file lists, ownership conflicts, and deterministic `amd-ucode.img` reproduction.
