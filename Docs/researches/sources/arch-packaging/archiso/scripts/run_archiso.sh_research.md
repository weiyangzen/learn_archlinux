# Research: `sources/arch-packaging/archiso/scripts/run_archiso.sh`

## Purpose
`run_archiso.sh` is a local launcher for Arch Linux ISO images through QEMU. It wraps architecture validation, boot-mode selection (UEFI/BIOS), optional Secure Boot, and default VM device/network/audio settings so users can boot Arch ISO artifacts consistently with one command.

## Important Symbols And Config
- `print_help()`: documents CLI usage and options.
- `cleanup_working_dir()`: removes temporary directory created by `mktemp`; registered via `trap ... EXIT`.
- `check_architecture()`: enforces boot-mode and architecture compatibility, checks OVMF firmware availability for UEFI, resolves `qemu_command` (`qemu-system-i386` for `i686`, otherwise `qemu-system-$arch`).
- `check_image()`: validates required `-i` image argument exists.
- `run_image()`: builds `qemu_options` array, then executes `"$qemu_command" "${qemu_options[@]}"`.

Key runtime variables:
- `arch` default `uname -m`, override via `-A`.
- `boot_type` default `uefi`, switch with `-b`/`-u`.
- `mediatype` default `cdrom`, set `hd` with `-d`.
- `secure_boot`, `accessibility`, `use_vnc` toggles via `-s`, `-a`, `-v`.
- `ovmf_code`/`ovmf_vars` readonly associative arrays map firmware paths per architecture.
- `working_dir` temporary directory stores writable copied UEFI vars file.

## Dependencies
- Required executables: architecture-specific `qemu-system-*` binary.
- For UEFI mode: OVMF firmware files from `edk2` package at hardcoded paths:
  - `x86_64`: `/usr/share/edk2/x64/OVMF_CODE.secboot.4m.fd`, `/usr/share/edk2/x64/OVMF_VARS.4m.fd`
  - `aarch64`: `/usr/share/edk2/aarch64/QEMU_CODE.fd`, `/usr/share/edk2/aarch64/QEMU_VARS.fd`
  - `riscv64`: `/usr/share/edk2/riscv64/RISCV_VIRT_CODE.fd`, `/usr/share/edk2/riscv64/RISCV_VIRT_VARS.fd`
- Shell features: Bash arrays, associative arrays, extended pattern matching in `[[ ... == @(...|...) ]]`.

## Integration Role
- Sits in `archiso/scripts` as an execution helper for built ISO images.
- Provides an operational bridge between produced ArchISO artifacts and test/validation runs in virtualization.
- Exposes a stable CLI surface likely used by developers/manual QA workflows rather than package hooks.

## Risks And Caveats
- Pattern matching portability risk: BIOS compatibility check uses extglob-style pattern in `[[ ... == @(...) ]]`; behavior depends on Bash pattern support assumptions.
- Host dependency rigidity: hardcoded OVMF paths can break on non-Arch hosts or path changes.
- Networking default: user-mode network forwards host TCP `60022` to guest `22`, which may conflict with local services.
- Resource assumptions: fixed memory (`3072 MiB`) and SMP (`4`) may be too high for constrained hosts.
- VNC mode exposure: `-v` binds VNC to `0.0.0.0` and `::`, making display reachable on all interfaces unless externally firewalled.
- Additional optical image (`-c`) is not validated for existence before QEMU launch, so failure is deferred.

## Study Notes
- Boot media is attached via virtio-scsi and toggled between `scsi-cd` and `scsi-hd` based on `mediatype`.
- UEFI flow copies VARS firmware to a temp writable file; CODE firmware remains read-only pflash.
- Secure Boot flag only affects UEFI path (`cfi.pflash01 secure` global property).
- KVM acceleration is enabled only for native arch or `i686` on `x86_64` host.
- Script fails fast (`set -eu`) and performs explicit user-facing error messages before exit.
