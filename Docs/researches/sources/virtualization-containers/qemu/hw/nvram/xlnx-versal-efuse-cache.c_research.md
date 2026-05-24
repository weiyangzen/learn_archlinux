# Research: sources/virtualization-containers/qemu/hw/nvram/xlnx-versal-efuse-cache.c

Source group: `group-036296-714b5bb1c927`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/nvram/Kconfig`
- **Purpose:** Declares build-time feature toggles for NVRAM/OTP/eFuse-related devices.
- **Important symbols/config:** `DS1225Y`, `AT24C` (`depends on I2C`), `MAC_NVRAM` (`select CHRP_NVRAM`), `NMC93XX_EEPROM`, `CHRP_NVRAM`, `XLNX_EFUSE*`, `XLNX_BBRAM`.
- **Dependency shape:** Xilinx variants chain via `select` (`VERSAL`/`ZYNQMP` -> `XLNX_EFUSE`; `XLNX_EFUSE`/`XLNX_BBRAM` -> `XLNX_EFUSE_CRC`).
- **Integration role:** Drives conditional compilation used in `meson.build` and final device availability per machine.
- **Risks:** `select` can force-enable internals unexpectedly; mis-set symbols can silently exclude devices.
- **Study notes:** Map each symbol to the matching `.c` file in `meson.build` to understand effective build graph.

### `sources/virtualization-containers/qemu/hw/nvram/aspeed_otp.c`
- **Purpose:** Aspeed OTP memory model with one-way programming semantics and optional block backend persistence.
- **Important symbols/config:** `AspeedOTPState`, `valid_program_data()`, `program_otpmem_data()`, `aspeed_otp_ops`, properties `size` and `drive`.
- **Dependencies:** QOM device APIs, `BlockBackend` (`blk_pread/pwrite/set_perm`), tracing (`trace_aspeed_otp_*`), guest-error logging.
- **Integration role:** Exposes MMIO OTP region plus internal `AddressSpace`; used under `CONFIG_ASPEED_SOC`.
- **Risks:** Programming logic is subtle (even/odd word behavior differs); invalid `size` blocks realize; backend write failures only log.
- **Study notes:** Verify intended bit-polarity math for odd/even rows against hardware docs before changing semantics.

### `sources/virtualization-containers/qemu/hw/nvram/bcm2835_otp.c`
- **Purpose:** Minimal BCM2835 OTP model; full register interface is mostly unimplemented, but OTP row storage is usable.
- **Important symbols/config:** `bcm2835_otp_get_row()`, `bcm2835_otp_set_row()` (OR-only efuse behavior), `BCM2835_OTP_*_REG` switch stubs.
- **Dependencies:** SysBus MMIO wiring, VM migration (`vmstate_bcm2835_otp`), QEMU logging.
- **Integration role:** Supports Raspberry Pi-related peripherals (e.g., mailbox) that consume OTP rows directly.
- **Risks:** Register read/write behavior is stubbed (`LOG_UNIMP`), so firmware expecting full controller behavior may fail.
- **Study notes:** Treat this as data-container fidelity, not controller-fidelity.

### `sources/virtualization-containers/qemu/hw/nvram/chrp_nvram.c`
- **Purpose:** Helper routines to construct CHRP partitioned NVRAM layouts used by OpenBIOS/SLOF.
- **Important symbols/config:** `chrp_nvram_create_system_partition()`, `chrp_nvram_create_free_partition()`, `chrp_nvram_set_var()`.
- **Dependencies:** `prom_envs`/`nb_prom_envs`, partition header helpers from `chrp_nvram.h`, `error_report`.
- **Integration role:** Shared formatter used by PowerPC/mac/sPAPR NVRAM models.
- **Risks:** On size failure it `exit(EXIT_FAILURE)` (hard fail); not recoverable at runtime.
- **Study notes:** Partition sizing/min_len alignment behavior matters for OpenBIOS compatibility.

### `sources/virtualization-containers/qemu/hw/nvram/ds1225y.c`
- **Purpose:** DS1225Y byte-addressable NVRAM emulation with optional file persistence.
- **Important symbols/config:** `NvRamState`, `nvram_read/write`, `nvram_post_load`, properties `size`, `filename`.
- **Dependencies:** SysBus, VMState migration, libc file I/O (`fopen/fseek/fputc/fwrite`), trace hooks.
- **Integration role:** Exposes MMIO byte store and persists across migration and process restart via backing file.
- **Risks:** Uses stdio persistence (not block layer); short read/write only logged; post-load reopens file in `"wb"` (truncate + rewrite).
- **Study notes:** Migration path intentionally rewrites whole image after restore.

### `sources/virtualization-containers/qemu/hw/nvram/eeprom93xx.c`
- **Purpose:** Serial EEPROM (93xx family) bit-level protocol emulation with migration compatibility hacks.
- **Important symbols/config:** `_eeprom_t`, `eeprom93xx_write/read/new/free/data`, opcode/state machine in `tick/command/address/data`.
- **Dependencies:** VMState with legacy conversion (`OLD_EEPROM_VERSION` hacks), device-owned vmstate registration.
- **Integration role:** Library-style device used by other hardware models over CS/SK/DI/DO pins.
- **Risks:** No timing emulation; protocol edge cases depend on clock transitions; contains intentional backward-compat VMState hacks.
- **Study notes:** Understand command decoding path (start bits -> opcode -> address -> data) before refactoring.

### `sources/virtualization-containers/qemu/hw/nvram/eeprom_at24c.c`
- **Purpose:** I2C AT24C EEPROM model with auto address-width handling and optional block-backed persistence.
- **Important symbols/config:** `EEPROMState`, I2C callbacks `event/recv/send`, properties `rom-size`, `address-size`, `writable`, `drive`.
- **Dependencies:** I2C slave framework, block backend perms/read/write, QOM realize/reset lifecycle.
- **Integration role:** Common small EEPROM for boards using I2C configuration/identity ROMs.
- **Risks:** Backing-file flush happens on I2C START/FINISH boundaries; partial-address read returns `0xff`; strict file-size matching.
- **Study notes:** `haveaddr/asize/cur` interaction is key to emulated wire protocol correctness.

### `sources/virtualization-containers/qemu/hw/nvram/fw_cfg-acpi.c`
- **Purpose:** Emits AML device node for fw_cfg in ACPI DSDT.
- **Important symbols/config:** `fw_cfg_acpi_dsdt_add()`, ACPI IDs `_HID=QEMU0002`, `_STA`, `_CCA`, `_CRS`.
- **Dependencies:** AML builder APIs and fw_cfg memory map entry.
- **Integration role:** Lets ACPI guests discover fw_cfg MMIO window.
- **Risks:** Incorrect memmap base/size would break guest discovery.
- **Study notes:** Simple glue file; behavior is defined by ACPI descriptors, not runtime logic.

### `sources/virtualization-containers/qemu/hw/nvram/fw_cfg-interface.c`
- **Purpose:** Registers `FW_CFG_DATA_GENERATOR_INTERFACE` QOM interface type.
- **Important symbols/config:** `fw_cfg_data_generator_interface_info`.
- **Dependencies:** QOM type system.
- **Integration role:** Enables external objects to generate fw_cfg file payloads via `get_data`.
- **Risks:** Minimal logic; failure modes mainly from misuse by generator implementations.
- **Study notes:** Pair with `fw_cfg_add_file_from_generator()` in `fw_cfg.c`.

### `sources/virtualization-containers/qemu/hw/nvram/fw_cfg.c`
- **Purpose:** Core fw_cfg device implementation (I/O/MMIO variants, DMA path, file directory, migration).
- **Important symbols/config:** `FWCfgEntry`, selector/read path (`fw_cfg_select`, `fw_cfg_data_read`), DMA engine (`fw_cfg_dma_transfer`), file APIs (`fw_cfg_add_*`, `fw_cfg_modify_*`), properties `dma_enabled`, `x-file-slots`, `acpi-mr-restore`.
- **Dependencies:** board/machine config, DMA/address-space APIs, ACPI filename conventions, migration subsections, tracing.
- **Integration role:** Main firmware data channel between QEMU and guest firmware/bootloader/kernel.
- **Risks:** Complex state/migration compatibility hacks (`version 1` offset format), strict uniqueness/sorting of fw_cfg file names, many fatal `exit(1)` paths on invalid boot config/file inputs.
- **Study notes:** Separate mental models for selector I/O path, DMA path, and dynamic file directory maintenance.

### `sources/virtualization-containers/qemu/hw/nvram/mac_nvram.c`
- **Purpose:** PowerMac-style NVRAM device and partition formatter for OpenFirmware + Mac OS X layouts.
- **Important symbols/config:** `MacIONVRAMState`, MMIO byte access with `it_shift`, `pmac_format_nvram_partition_*`, Adler32 for OSX partition.
- **Dependencies:** CHRP partition helpers, block backend persistence, VMState, trace/logging, zlib `adler32`.
- **Integration role:** Provides board NVRAM content and persistence for classic PowerMac guests.
- **Risks:** Requires exact backend length; `it_shift` remaps addressing and can be misconfigured; partial reset logic intentionally empty.
- **Study notes:** Formatting functions are as important as MMIO behavior for boot compatibility.

### `sources/virtualization-containers/qemu/hw/nvram/meson.build`
- **Purpose:** Build wiring for nvram subtree.
- **Important symbols/config:** `system_ss.add(when: 'CONFIG_*')` mappings, `specific_ss` for `CONFIG_PSERIES`.
- **Dependencies:** Kconfig-produced `CONFIG_*` flags.
- **Integration role:** Determines which device models are compiled per target.
- **Risks:** Feature silently absent if config flag off; cross-file coupling with Kconfig `select`s.
- **Study notes:** Use as authoritative source-to-config map.

### `sources/virtualization-containers/qemu/hw/nvram/npcm7xx_otp.c`
- **Purpose:** NPCM7xx OTP fuse-array/key-storage models with shared core and class-specific register behavior.
- **Important symbols/config:** `NPCM7xxOTPClass` with per-class `mmio_ops`, ECC helper `npcm7xx_otp_array_write`, command flow via `FCTL_*`.
- **Dependencies:** SysBus MMIO, resettable framework, VMState, bitops/logging.
- **Integration role:** Emulates OTP controller programming/read commands and exposed arrays for NPCM SoCs.
- **Risks:** Simplified programming semantics (bit-position OR) and unimplemented `FKEYIND`; command sequencing must be exact.
- **Study notes:** Distinguish generic register handler from subclass overrides (`FUSTRAP` majority vote vs `FKEYIND` stub).

### `sources/virtualization-containers/qemu/hw/nvram/nrf51_nvm.c`
- **Purpose:** nRF51 NVMC + FICR/UICR + flash erase/write behavior model.
- **Important symbols/config:** `ficr_content` constant, `uicr_content` mutable state, `io_write` handling `ERASE*`, flash `rom_device` write path.
- **Dependencies:** SysBus/MMIO, rom-device memory region APIs, VMState.
- **Integration role:** Provides MCU non-volatile behavior for firmware that manipulates NVMC and info registers.
- **Risks:** Flash write assumes 32-bit writes (`ldl/stl`), erase/write gated by config bits only (timing not modeled), hardcoded FICR fixture values.
- **Study notes:** Key invariant: writes are 1->0 only; erase restores `0xFF`.

### `sources/virtualization-containers/qemu/hw/nvram/spapr_nvram.c`
- **Purpose:** sPAPR virtual NVRAM device with RTAS fetch/store services and migration support.
- **Important symbols/config:** `SpaprNvram`, `rtas_nvram_fetch/store`, size bounds (`8KiB..1MiB`), `drive` property.
- **Dependencies:** Spapr VIO/RTAS stack, block backend, CHRP helpers, VM state-change callback after migration.
- **Integration role:** Supplies guest-visible RTAS NVRAM interface in pseries machines.
- **Risks:** Runtime writes can fail via backend (`RTAS_OUT_HW_ERROR`); migration defers backend sync via VM-change callback.
- **Study notes:** Observe separation: in-memory authoritative buffer vs backend persistence timing.

### `sources/virtualization-containers/qemu/hw/nvram/trace-events`
- **Purpose:** Tracepoint declarations for nvram subsystem.
- **Important symbols/config:** aspeed OTP programming/conflict bits, DS1225Y read/write, fw_cfg add/select/read, mac nvram read/write.
- **Dependencies:** QEMU tracing backend generation.
- **Integration role:** Debug/observability surface for core state transitions.
- **Risks:** Missing tracepoints in complex paths (e.g., some error-only flows) can limit diagnosis.
- **Study notes:** Correlate with callsites in each `.c` file to map runtime narratives.

### `sources/virtualization-containers/qemu/hw/nvram/trace.h`
- **Purpose:** Local include bridge to generated trace header.
- **Important symbols/config:** `#include "trace/trace-hw_nvram.h"`.
- **Dependencies:** Build-generated trace artifacts.
- **Integration role:** Enables compile-time trace call resolution across nvram files.
- **Risks:** Build-system mismatch can break include generation.
- **Study notes:** No logic; purely infrastructural.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-bbram.c`
- **Purpose:** Xilinx BBRAM controller model with key storage, zeroize, CRC check, lock and IRQ logic.
- **Important symbols/config:** register block (`REG32`/`FIELD`), `BBRAM_PGM_MAGIC`, `crc-zpads`, custom `drive` property allowing post-realize attach.
- **Dependencies:** register framework (`register_init_block32`), block backend, efuse CRC helper, VMState.
- **Integration role:** Security-key storage companion to Xilinx efuse ecosystem; persistent or volatile depending on backend.
- **Risks:** Mode/lock gating is strict; read-only backend quietly disables persistence; special `BBRAM_8` behavior changes with `crc-zpads`.
- **Study notes:** Track pre/post write hooks per register; most behavior is in callbacks, not raw read/write.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-efuse-crc.c`
- **Purpose:** Shared CRC computation used for Xilinx eFuse/BBRAM key integrity checks.
- **Important symbols/config:** `xlnx_efuse_u37_crc()` (37-bit feed model), `xlnx_efuse_calc_crc(data, u32_cnt, zpads)`.
- **Dependencies:** None beyond core headers; consumed by efuse/bbram models.
- **Integration role:** Canonical software implementation of hardware-compatible CRC pipeline.
- **Risks:** Algorithm-specific bit slicing is easy to regress; ordering (reverse index, zero-padding) matters.
- **Study notes:** Preserve exact feed order and table; this is compatibility-critical.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-efuse.c`
- **Purpose:** Base Xilinx eFuse storage object with one-way bit programming, RO-bit enforcement, backend persistence.
- **Important symbols/config:** `xlnx_efuse_get/set_bit`, `xlnx_efuse_k256_check`, `xlnx_efuse_tbits_check`, properties `efuse-nr`, `efuse-size`, `init-factory-tbits`, `read-only`, `drive`.
- **Dependencies:** block backend, qdev property array handling, CRC helper.
- **Integration role:** Shared backing model linked by ZynqMP/Versal efuse controllers and caches.
- **Risks:** Misconfigured `efuse-size` (must be multiple of 32) fails realize; RO-bit list semantics depend on sort+bsearch.
- **Study notes:** Distinguish base bit-array semantics from controller policy in other files.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-versal-efuse-cache.c`
- **Purpose:** Versal eFuse cache MMIO view exposing read-only row data from linked efuse device.
- **Important symbols/config:** `efuse_cache_read()` row fetch/assembly logic; `efuse` link property.
- **Dependencies:** linked `XlnxEFuse`, sysbus MMIO.
- **Integration role:** Front-end cache window used by guest software to read efuse contents.
- **Risks:** Unaligned reads rely on little-endian shift assumptions; writes always rejected with guest error.
- **Study notes:** Function is intentionally thin wrapper around `xlnx_versal_efuse_read_row()`.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-versal-efuse-ctrl.c`
- **Purpose:** Versal eFuse controller register model (program/read ops, locking policy, IRQs, CRC status).
- **Important symbols/config:** large `REG32` map, lock policy helpers (`efuse_pgm_locked`, `efuse_bit_locked`), CRC status writers, `pg0-lock` property, linked `efuse`.
- **Dependencies:** register framework, base efuse object, VMState, IRQ line.
- **Integration role:** Implements guest-visible control plane over shared efuse storage.
- **Risks:** Complex lock matrix (global, row, fuse-bit, page-specific) is high regression risk; many sticky/error bits depend on guest clearing behavior.
- **Study notes:** Read with two passes: (1) register hook table, (2) lock/read policy helpers.

### `sources/virtualization-containers/qemu/hw/nvram/xlnx-zynqmp-efuse.c`
- **Purpose:** ZynqMP eFuse controller/cache register model atop shared efuse storage.
- **Important symbols/config:** register map up to key rows, cache sync (`zynqmp_efuse_sync_cache`), program/read handlers, linked `efuse` property.
- **Dependencies:** register framework, base efuse API, VMState, IRQ.
- **Integration role:** Provides ZynqMP-specific security/config efuse interface and cache mirrors (`SEC_CTRL`, `DNA`, `PPK*`, etc.).
- **Risks:** Access-control masks for readable rows are manually encoded; page remapping (skip array 1) and lock/error behavior are easy to break.
- **Study notes:** Key workflow: write address register triggers operation immediately; many regs are cache mirrors marked RO.

