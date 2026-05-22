# Research: sources/arch-packaging/mkinitcpio/man/mkinitcpio.8.adoc

## Purpose
Primary operational man page for `mkinitcpio(8)`. It specifies command-line interface, preset model, install-hook API, runtime-hook semantics, and early CPIO/UKI behavior used to build Arch Linux initramfs images.

## Important symbols/config
- Global command options documented in depth: `-c`, `-g`, `-k`, `-p`, `-P`, `-R`, `-S`, `-A`, `-I`, `-t`, `-r`, `-z`, `--nopost`, `-U` and verbosity/help/version controls.
- UKI-specific options: `--cmdline`, `--no-cmdline`, `--splash`, `--uefistub`, `--ukiconfig`, `--no-ukify`, `--kernelimage`, `--osrelease`.
- Preset contract variables:
- `PRESETS` array.
- `<preset>_kver`, `<preset>_config`, `<preset>_image`/`<preset>_uki`.
- Optional `<preset>_cmdline`, `<preset>_splash`, `<preset>_kerneldest`, `<preset>_options`.
- Install-hook API surface:
- File/module helpers (`add_module`, `add_binary`, `add_file`, `add_dir`, `add_full_dir`, `add_symlink`, etc.).
- Module selection helpers (`add_all_modules`, `add_checked_modules`, symbol-based variants).
- Hook registration helpers (`add_runscript`, `add_udev_rule`, `add_initcpio_binary`).
- Runtime hook lifecycle entry points: `run_earlyhook`, `run_hook`, `run_latehook`, `run_cleanuphook`.
- Early CPIO semantics, including handling of microcode and uncompressed early archive behavior.

## Dependencies
- Relies on mkinitcpio shell ecosystem and helper functions exposed to install hooks.
- Integrates with kernel module tree and compression utilities.
- UKI path depends on `ukify` availability (unless `--no-ukify`) or UEFI stub tooling.
- Interacts with preset files under `@SYSCONFDIR@/mkinitcpio.d` and config file `@SYSCONFDIR@/mkinitcpio.conf`.

## Integration role
- Canonical operator/developer reference for image construction behavior.
- Defines the implicit API contract used by custom hooks and downstream packaging.
- Bridges configuration (`mkinitcpio.conf(5)`), presets, and post-generation inspection tools (`lsinitcpio(1)`).

## Risks
- High surface area means behavior/docs drift risk, especially around UKI defaults and option precedence.
- Hook API misuse can silently produce boot failures; docs describe power features with limited guardrails.
- Compression override and custom include paths can create valid-but-unbootable images if misconfigured.
- Preset self-invocation behavior (mkinitcpio calling itself per preset) can surprise maintainers during debugging.

## Study notes
- This document is both user manual and API reference for hook authors.
- Option precedence is critical: CLI + presets + hook-side logic can override each other.
- Early CPIO and UKI sections are key for modern secure boot chains and microcode handling.
