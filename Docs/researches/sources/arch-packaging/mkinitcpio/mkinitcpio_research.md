# Research: sources/arch-packaging/mkinitcpio/mkinitcpio

## Purpose
Main mkinitcpio CLI engine: parses options/presets, assembles buildroot, runs hooks, packages initramfs, optionally builds UKIs, and runs post hooks.

## Important symbols/config
- Core globals configure library/config/hook paths via templated defaults and `MKINITCPIO_*` env overrides.
- CLI capabilities include presets (`-p/-P`), add/skip hooks, include files, custom build dirs, compression selection, module root, and UKI options.
- Key workflow functions:
  - `resolve_kernver`, `compute_d_fwpath`, `compute_hookset`.
  - `build_image` with early CPIO prepend, compression handling (`cat/xz/lz4/zstd`), reproducible timestamps, and safety temp-file rename.
  - `decompress_firmware` when `MODULES_DECOMPRESS=yes`.
  - UKI flow: `uki_init`, `uki_add_section`, `uki_assemble`, `build_uki` (ukify preferred, objcopy fallback).
  - Preset executor `process_preset` including remove mode.
  - Post processing `run_post_hooks`.
- Validation and safety:
  - `check_path` input guardrails.
  - Compression fallback to gzip for kernels <5.9.
  - Environment sanitization and strict trap-based build error accumulation.

## Dependencies
- Sources `functions`; relies on many host tools (`bsdtar`, compression utilities, depmod, ldconfig, objcopy/ukify, realpath, awk, grep, find).
- Depends on hook/install/post script directories and `mkinitcpio.conf` + optional drop-ins.

## Integration role
- Central orchestrator linking config, hook APIs, filesystem assembly, UKI generation, and packaging integration.

## Risks
- Large global-state shell program; subtle ordering or trap changes can regress boot artifacts.
- Preset recursion/misconfiguration can create confusing behavior.
- UKI section inputs (`cmdline`, splash, os-release) must remain deterministic and validated.

## Study notes
- Best entrypoint for architecture understanding; pair with `functions` and `init_functions` for full lifecycle (build time + boot time).
