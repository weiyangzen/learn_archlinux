# Research: sources/arch-packaging/packages/networkmanager/PKGBUILD

## Purpose
Primary Arch packaging recipe for NetworkManager, defining source retrieval, build/test flags, and split-package installation layout.

## Important symbols/config
- Identity/version: `pkgbase=networkmanager`, `pkgver=1.56.1`, `pkgrel=1`, `arch=(x86_64)`.
- Split outputs: `networkmanager`, `libnm`, `nm-cloud-setup`, `networkmanager-docs`.
- Source retrieval: signed git tag with substitution `${pkgver/[a-z]/-&}` and fixed `b2sums`.
- Trust model: curated `validpgpkeys` list for upstream tag signature verification.
- Build system: Meson via `arch-meson`, with key options:
  - `-D b_lto=true` to enforce LTO.
  - `-D suspend_resume=systemd`, `-D polkit_noauth_group=wheel`, `-D selinux=false`.
  - Feature toggles like `-D iwd=true`, `-D teamdctl=true`, `-D docs=true`, `-D qt=false`.
- Test hook: `NMTST_FORCE_REAL_ROOT=1 meson test -C build --print-errorlogs`.
- Packaging helper `_pick()` moves install artifacts into temporary per-subpackage trees.
- `package_networkmanager()` injects Arch defaults:
  - creates `/etc/NetworkManager/NetworkManager.conf`.
  - sets connectivity check URI `http://ping.archlinux.org/nm-check.txt`.
  - marks config backup file and adds GPL dual-license note.

## Dependencies
- Extensive `makedepends` (toolchain, networking backends, docs/introspection stack).
- Runtime dependency partitioning:
  - `networkmanager` daemon/client essentials.
  - `libnm` ABI/runtime subset with `provides=(libnm.so)`.
  - `nm-cloud-setup` shell/cloud helper runtime.
  - `networkmanager-docs` contains API docs only.

## Integration role
Acts as the authoritative build orchestration node for Arch packaging: generates `.SRCINFO`, produces multiple binary packages, and encodes Arch-specific policy/default behavior.

## Risks
- Duplicate `vala` in `makedepends` indicates small maintenance drift.
- Connectivity URL is HTTP (not HTTPS); policy or availability changes could affect connectivity checks.
- `_pick` path globs and `globstar` usage are fragile if upstream install paths change.
- Commented unshipped OVS drop-in (`FS#69138`) documents known packaging gap; risk persists if users expect OVS integration.
- Signed tag and checksum updates are mandatory for version bumps; mismatch breaks reproducibility.

## Study notes
- Any change to Meson options can alter runtime behavior significantly; review against upstream defaults before toggling.
- Split package boundaries (`libnm` vs `networkmanager`) are key ABI/contracts for downstream consumers.
- Regenerate `.SRCINFO` after edits to avoid repo metadata skew.
