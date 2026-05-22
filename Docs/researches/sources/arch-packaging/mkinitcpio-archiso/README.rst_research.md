# Research: sources/arch-packaging/mkinitcpio-archiso/README.rst

## Purpose
Primary project overview for mkinitcpio-archiso: scope, dependencies, installation, governance, release verification, and licensing.

## Important symbols/config
- Scope: mkinitcpio integration for archiso in early userspace (initrd context).
- Runtime dependency list includes: `bash`, `coreutils`, `curl`, `device-mapper`, `gnupg`, `openssl`, `mkinitcpio`, `mkinitcpio-nfs-utils`, `nbd`, `util-linux`, optional `pv`, plus `ca-certificates-utils` for HTTP PXE.
- Development check dependencies: `shellcheck`, `shfmt` (`make check`).
- Install command supports `DESTDIR` and `PREFIX`.
- Release trust model:
  - tags signed by maintainers’ PGP keys.
  - key retrieval and `git verify-tag` workflow documented.
  - historical split noted: pre-v58 in `archiso`, post-v57 as separate project.

## Dependencies
- References local docs (`docs/`, `CONTRIBUTING.rst`, `AUTHORS.rst`, `LICENSE`).
- Depends on Arch Linux GitLab for source/release process.
- Couples to package-level dependencies required by runtime hooks.

## Integration role
Entry point tying together technical usage, contributor onboarding, communication channels, and release validation practices.

## Risks
- Dependency list may drift if hook/runtime requirements change without README updates.
- External links (mailing list/IRC/GitLab) can change and require maintenance.

## Study notes
- README emphasizes operational trust and verification (signed tags), not just installation mechanics.
