# Research: sources/virtualization-containers/qemu/hw/hppa/hppa_hardware.h

Source group: `group-036244-c7edb1782774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/hppa/Kconfig`
- **Purpose**: Defines `CONFIG_HPPA_B160L` machine feature gate for HPPA system emulation components.
- **Important symbols/configuration**:
  - `config HPPA_B160L` defaults `y`, depends on `HPPA`.
  - `imply` pulls optional subsystems (`PCI_DEVICES`, `E1000_PCI`, `USB_OHCI_PCI`, `VIRTIO_VGA`).
  - `select` hard-enables core chips/devices (`ASTRO`, `DINO`, `LASI`, `DIVA_GSP`, ISA/PIC/IDE/RTC/SCSI/parallel/graphics pieces).
- **Dependencies**: Kconfig graph ties HPPA machine support to PCI, ISA, storage, RTC, serial, and graphics components.
- **Integration role**: Build-time feature switch controlling which HPPA machine implementation code is compiled and which hardware models are guaranteed present.
- **Risks**:
  - Heavy `select` usage can force-enable components unexpectedly.
  - `imply` can lead to config-dependent runtime feature availability (less strict than `select`).
- **Study notes**: Map each selected symbol to the concrete device init path in `machine.c` to verify config/runtime parity.

## FILE: `sources/virtualization-containers/qemu/hw/hppa/hppa_hardware.h`
- **Purpose**: Shared HPPA hardware memory map/constants header used by both QEMU and seabios-hppa.
- **Important symbols/configuration**:
  - Firmware layout: `FIRMWARE_START/END/HIGH`.
  - RAM remap windows: `RAM_MAP_HIGH1`, `RAM_MAP_HIGH2`.
  - Core HPAs: `DINO_HPA`, `LASI_HPA`, `CPU_HPA`, `ASTRO_HPA`, etc.
  - Boot/IO helpers: `FW_CFG_IO_BASE`, serial port aliases, `HPA_DISABLED_DEVICE`.
  - CPU/platform limits: `HPPA_MAX_CPUS`, `CPU_CLOCK_MHZ`, control register conventions.
- **Dependencies**: Consumed by machine init/reset/device mapping code; cross-repo ABI-like contract with firmware.
- **Integration role**: Canonical address/constant source for HPPA board wiring.
- **Risks**:
  - Any constant drift between QEMU and seabios-hppa can break boot/device discovery.
  - Hard-coded addresses mean overlap/regression risk when adding new MMIO regions.
- **Study notes**: Treat as compatibility surface; changes require synchronized firmware-side validation.

## FILE: `sources/virtualization-containers/qemu/hw/hppa/machine.c`
- **Purpose**: Main HPPA machine implementation: CPU/memory topology, chipset/device init, firmware/kernel loading, and reset/NMI behavior.
- **Important symbols/configuration**:
  - Core state: `HppaMachineState` (`lasi_dev`, `memsplit_addr`), `cpu[]`, `firmware_entry`.
  - Translation hooks: `translate_pa10`, `translate_pa20`, `linux_kernel_virt_to_phys`.
  - Boot plumbing: `create_fw_cfg()` publishes CPU/memory/power/rtc/debug metadata and min firmware version.
  - Machine constructors: `machine_HP_715_init`, `machine_HP_B160L_init`, `machine_HP_C3700_init`, `machine_HP_A400_init`.
  - Lifecycle: `hppa_machine_reset`, `hppa_nmi`, class init blocks for machine defaults/CPU constraints.
- **Dependencies**:
  - QEMU core subsystems (memory regions, reset/runstate, loader, fw_cfg).
  - HPPA CPU target helpers.
  - Device models: LASI, DINO, ASTRO/ELROY, serial/parallel/PS2, SCSI, NICs, USB, graphics.
- **Integration role**:
  - Board orchestration layer binding generic QEMU infrastructure + HPPA-specific chips into concrete machine types.
  - Exposes boot-time contract to firmware via `fw_cfg` and CPU registers on reset.
- **Risks**:
  - Address-map complexity (`splitaddr`, remap windows, firmware bounds) can cause overlap or hard-to-debug boot failures.
  - Global static CPU array/state may complicate reentrancy/tests.
  - Multiple `exit(1)` error paths can terminate emulator abruptly rather than graceful machine-init failure.
  - CPU model/machine mismatch checks are strict; wrong defaults or CLI overrides fail hard.
- **Study notes**:
  - Trace init flow in order: common CPU/memory -> machine-specific chipset/devices -> tail (NIC/graphics/fw/kernel).
  - Validate fw_cfg keys against firmware consumer expectations.
  - Pay attention to 32-bit vs 64-bit behavior split (PA1.x vs PA2.0), especially memory aliasing and firmware choice.

## FILE: `sources/virtualization-containers/qemu/hw/hppa/meson.build`
- **Purpose**: Build-system hook for HPPA hardware sources.
- **Important symbols/configuration**:
  - `hppa_ss.add(when: 'CONFIG_HPPA_B160L', if_true: files('machine.c'))`.
  - Registers source set in `hw_arch`.
- **Dependencies**: Meson source-set + Kconfig-derived `CONFIG_HPPA_B160L`.
- **Integration role**: Ensures HPPA machine implementation is compiled only when config symbol is enabled.
- **Risks**:
  - Single-gate model means all machine variants in `machine.c` rely on `CONFIG_HPPA_B160L` naming, which can be semantically confusing.
- **Study notes**: Confirm whether symbol name reflects historical default machine rather than full HPPA platform scope.

## FILE: `sources/virtualization-containers/qemu/hw/hppa/trace.h`
- **Purpose**: Trace include bridge for HPPA hardware module.
- **Important symbols/configuration**:
  - Includes generated header `trace/trace-hw_hppa.h`.
- **Dependencies**: QEMU trace generation pipeline.
- **Integration role**: Local entry point for trace events declared for this module.
- **Risks**:
  - If trace event definitions are missing/misaligned, include may compile but provide no useful observability.
- **Study notes**: Check corresponding trace-events file to see actual HPPA instrumentation coverage.

