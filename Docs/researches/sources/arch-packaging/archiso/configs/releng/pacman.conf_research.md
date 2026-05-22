# Research: sources/arch-packaging/archiso/configs/releng/pacman.conf

## Purpose
Provides the pacman configuration used by releng build/install contexts, defining signature policy, download behavior, architecture, and enabled repositories.

## Important Symbols / Config
- `[options]`:
  - `HoldPkg = pacman glibc`: avoids accidental replacement of critical package manager/libc packages.
  - `Architecture = auto`: resolves packages for current architecture.
  - `ParallelDownloads = 5`: allows concurrent fetches.
  - `SigLevel = Required DatabaseOptional`: enforces package signatures while allowing unsigned DB metadata.
  - `LocalFileSigLevel = Optional`: local file signatures are not strictly required.
- Enabled repos:
  - `[core]` and `[extra]` via `/etc/pacman.d/mirrorlist`.
- Disabled by default:
  - `core-testing`, `extra-testing`, `multilib-testing`, `multilib` are commented.

## Dependencies
- Depends on populated keyring (`pacman-key --init` and `--populate archlinux`) for signature validation.
- Depends on mirrorlist presence and availability in build/runtime environment.

## Integration Role
Defines package trust and source boundaries for the releng profile. It directly controls what versions/channels can enter ISO build and bootstrap flows.

## Risks
- Keeping testing repos disabled improves stability but may delay access to urgent pre-release fixes.
- `DatabaseOptional` relaxes metadata signature enforcement, trading strictness for operational flexibility.
- Mirror availability/quality can affect reproducibility and build reliability.

## Study Notes
- File is near-default Arch pacman template with selective production-safe overrides.
- Any repo change here has high blast radius across both bootstrap and full package manifest resolution.
