# Research: `sources/arch-packaging/mkinitcpio/libalpm/scripts/mkinitcpio`

## Purpose
This Bash hook helper coordinates `mkinitcpio` behavior during package manager transactions. It consumes changed file paths from stdin plus an action argument (`install`/`remove`), then:
- creates or preserves mkinitcpio preset files,
- copies/removes kernel and initramfs-related artifacts,
- decides whether to rebuild specific presets (`-p <pkgbase>`) or all presets (`-P`),
- invokes `mkinitcpio` at the end of install flows when needed.

## Important Symbols and Config
- `set -e`: hard-fail on command errors unless explicitly tolerated.
- Globals:
  - `args=()`: accumulator for mkinitcpio CLI args.
  - `package` (int): set when non-kernel package changes require broad mkinitcpio refresh logic.
  - `extramodules` (int): marks `.../extramodules/` events.
- `install_preset(pkgbase, preset)`: installs preset from `/usr/share/mkinitcpio/hook.preset` or restores `.pacsave`.
- `generate_presets()`: creates presets for discovered `/usr/lib/modules/*/pkgbase` entries.
- `remove_preset()`: removes template-identical preset or renames custom preset to `.pacsave`.
- `is_kernelcopy(preset_kver)`: treats `*_kver` as copy-target only when it is an absolute path and not owned by a package (`pacman -Qoq`).
- `read_preset(pkgbase)`: parses sourced preset variables (`PRESETS`, `*_image`, `*_uki`, `*_kver`, `ALL_*`) into deduplicated `filelist` and `kernellist`.
- `install_kernel(pkgbase)`: ensures preset exists, reads preset layout, copies kernel to configured copy destinations, and queues `-p pkgbase`.
- `remove_kernel(pkgbase)`: loads preset-derived output paths, triggers mount access (`stat`) for `/boot` and `/efi`, deletes generated artifacts, then removes/preserves preset.
- `add_pkgbase_to_args(pkgbase)`: deduplicates per-kernel rebuild args.

## Dependencies
- Runtime tools: `mkinitcpio`, `pacman`, `sed`, `install`, `cmp`, `mv`, `rm`, `stat`, `sort`, `compgen`.
- Shell features: Bash arrays, namerefs (`declare -n`), process substitution (`<(...)`), globbing options.
- Filesystem contracts:
  - Preset template: `/usr/share/mkinitcpio/hook.preset`
  - Preset dir: `/etc/mkinitcpio.d/*.preset`
  - Kernel metadata: `/usr/lib/modules/*/pkgbase`
  - Output locations typically under `/boot` and `/efi/EFI/Linux`

## Integration Role
This script is part of mkinitcpio’s `libalpm` integration path, intended to run from pacman transaction hooks. It bridges package file-change events to boot artifact lifecycle management:
- kernel package install/remove events map to targeted artifact copy/removal,
- non-kernel package changes can escalate to all-preset regeneration (`mkinitcpio -P`) when presets exist,
- preset lifecycle is preserved to avoid data loss (template detection + `.pacsave` fallback).

## Risks and Edge Cases
- Implicit global coupling: `install_kernel` copies from `${line}` (from outer transaction loop) rather than a local source variable; functional in current control flow but fragile to refactors.
- Environment assumptions: path handling relies on expected hook execution context and filesystem layout (`/boot`, `/efi`, `/usr/lib/modules/...`).
- Preset sourcing executes shell content from preset files; malformed/custom presets can alter behavior.
- `set -e` + mixed tolerated failures requires careful maintenance; unexpected command failures could abort hook execution.
- `is_kernelcopy` ownership heuristic depends on package database consistency.

## Study Notes
- Rebuild strategy is intentionally conservative: deduplicates targets, escalates to `-P` on package-wide changes, and avoids duplicate `-p` entries.
- Preset removal behavior preserves user customization by comparing against canonical template before deletion.
- Deduplication of file and kernel lists uses `sort -uz` over NUL-delimited streams to safely handle unusual path characters.
