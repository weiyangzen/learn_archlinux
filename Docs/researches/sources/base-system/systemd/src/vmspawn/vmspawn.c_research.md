# Research: sources/base-system/systemd/src/vmspawn/vmspawn.c

Source group: `group-008892-6d71c910b200`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/vmspawn/vmspawn.c`

### Purpose
`vmspawn.c` is the main CLI/runtime orchestrator for `systemd-vmspawn`. It parses user/environment input, validates VM boot configuration, builds QEMU config + command line, launches helper processes (virtiofsd/swtpm/journal forwarding), drives QEMU device setup over QMP, manages lifecycle via `sd-event`, and optionally registers the VM with systemd-machined.

### Important Symbols / Configuration
- **Core argument state**: many `static arg_*` globals define VM behavior (image/directory boot, firmware, networking, TPM, credentials, mounts, console, registration, etc.).
- **State persistence modes**: `StateMode` (`STATE_OFF`, `STATE_AUTO`, `STATE_PATH`) controls TPM and EFI NVRAM sidecar state handling.
- **PCIe root-port packing limits**:
  - `VMSPAWN_PCIE_PACK_BASE_SLOT`, `VMSPAWN_PCIE_PACK_END_SLOT`, `VMSPAWN_PCIE_PACK_MAX_PORTS`
  - Used to pre-allocate root ports for QMP hotplug on PCIe machines.
- **Disk serial constraints**:
  - `DISK_SERIAL_MAX_LEN_*` and `disk_serial()` enforce bus-specific limits; long names are SHA-256 truncated.
- **Main flow functions**:
  - `parse_environment()`, `parse_argv()`, `verify_arguments()`
  - `determine_names()`, `determine_kernel()`
  - `run_virtual_machine()` (primary orchestration)
- **Device/boot helpers**:
  - `prepare_primary_drive()`, `prepare_extra_drives()`, `prepare_device_info()`
  - `cmdline_add_ovmf()`, `cmdline_add_credentials()`, `cmdline_add_kernel_cmdline()`
  - `discover_boot_entry()`, `kernel_cmdline_maybe_append_root()`
- **Lifecycle/event handlers**:
  - `on_child_exit()`, `shutdown_vm_graceful()`, `on_request_stop()`
  - VSOCK notify path: `open_vsock()`, `setup_notify_parent()`, `read_vsock_notify()`

### Dependencies
- **systemd core libs**: `sd-bus`, `sd-event`, `sd-daemon`, varlink helpers, option parser, logging.
- **QEMU integration**: config writer (`vmspawn-qemu-config.h`) + live control (`vmspawn-qmp.h`).
- **Machine management**: scope allocation, machined registration, polkit interaction.
- **Storage/boot plumbing**: image dissection, bootspec parsing, snapshot handling, mount helpers.
- **Runtime helpers**: `virtiofsd`, `swtpm`, `systemd-socket-activate`, `ssh-keygen`.

### Integration Role
This file is the **top-level coordinator** between user intent and lower-level modules:
1. Normalize config from CLI/env.
2. Select boot strategy (firmware vs direct kernel, image vs directory).
3. Launch helper daemons and prepare credentials/mount semantics.
4. Start QEMU paused, configure devices via QMP, then resume.
5. Attach buses/signals/events for shutdown, status propagation, and cleanup.
6. Register/unregister VM identity with systemd services.

### Risks / Edge Cases
- **Option interaction complexity**: many constraints (`--ephemeral` vs extra-drive, RAM max/slots, bind-user dependencies, forward-journal requirements).
- **Security-sensitive fallbacks**:
  - Credentials may fall back to kernel cmdline when SMBIOS/fw_cfg unavailable (explicitly noted as exposing to unprivileged userspace).
- **Confidential VM strictness** (`--coco=sev-snp`): enforced incompatibilities (requires KVM, x86_64, UEFI path firmware, direct kernel boot, no SMBIOS credentials).
- **Runtime helper availability**: failures in finding/starting `virtiofsd`, `swtpm`, or bus-over-SSH paths can change behavior or force hard-kill fallback.
- **Resource scaling limits**: PCIe root-port cap and numerous child helpers can become operational bottlenecks with many mounts/drives.

### Study Notes
- Read this file as a **pipeline**: parse → determine → verify → launch/configure → event loop.
- For architecture behavior, track `ARCHITECTURE_*` feature gates; many branches are arch-specific.
- QMP setup path is central for understanding modern device attach model (fd-passing + hotplug) vs legacy static cmdline device declaration.
- Sidecar persistence (`.tpmstate`, `.efinvramstate`) and ephemeral snapshot logic are key to reproducibility/state semantics.
- Signal handling + graceful shutdown over SSH D-Bus is notable: tries clean in-guest poweroff first, then host-side kill fallback.

