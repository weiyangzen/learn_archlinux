# Research: sources/virtualization-containers/qemu/include/hw/nvram/xlnx-zynqmp-efuse.h

Source group: `group-036405-319ffbf42e52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/nvram/aspeed_otp.h`
- **Purpose:** Declares QOM device state for ASPEED OTP (one-time-programmable) memory emulation.
- **Important symbols/config:** `TYPE_ASPEED_OTP`, `AspeedOTPState` with `size`, `storage`, MMIO region (`mmio`), and internal `AddressSpace as`.
- **Dependencies:** `system/memory.h`, `hw/block/block.h`, `system/address-spaces.h` (memory mapping + optional block backend persistence).
- **Integration role:** Serves as backing state contract used by implementation/board code to expose OTP via MMIO and potentially persistent block storage.
- **Risks:** Header exposes storage pointer and size only; write-once policy enforcement must be fully in `.c` logic. `blk` optionality and synchronization with `storage` are potential consistency points.
- **Study notes:** Check realize/reset paths for how `blk` is loaded/flushed and where OTP immutability is enforced.

## `sources/virtualization-containers/qemu/include/hw/nvram/bcm2835_otp.h`
- **Purpose:** Defines BCM2835 OTP sysbus/MMIO model interface and register/row constants.
- **Important symbols/config:** `BCM2835_OTP_ROW_COUNT` (66), register offsets (`BOOTMODE`..`INIT_STATUS`), customer/private-key row ranges, lock constants (`LOCK_NUM1/2`), row lock bit (`ROW_32_LOCK`), accessor APIs `bcm2835_otp_get_row/set_row`.
- **Dependencies:** `SysBusDevice`, QOM (`qom/object.h`), `MemoryRegion`.
- **Integration role:** Provides OTP rows to SoC model/firmware flows and exposes programmable/lockable OTP semantics.
- **Risks:** Lock semantics and undocumented row behavior are easy to mis-model; row bounds and side effects of `set_row()` are critical correctness points.
- **Study notes:** Validate how register protocol maps to `otp_rows[]` and whether writes are blocked after lock magic sequence.

## `sources/virtualization-containers/qemu/include/hw/nvram/chrp_nvram.h`
- **Purpose:** CHRP/OpenBIOS NVRAM partition header format and helper APIs.
- **Important symbols/config:** `ChrpNvramPartHdr`, partition signatures (`CHRP_NVPART_SYSTEM`, `CHRP_NVPART_FREE`), inline `chrp_nvram_finish_partition()` computes BE length (`size >> 4`) and checksum.
- **Dependencies:** `qemu/bswap.h` for endian conversion.
- **Integration role:** Utility layer for building firmware-compatible NVRAM partition tables.
- **Risks:** Size must be 16-byte granular; checksum algorithm is bespoke and easy to break if header layout changes.
- **Study notes:** Cross-check callers for minimum/maximum partition length handling and fatal behavior of `chrp_nvram_create_system_partition()`.

## `sources/virtualization-containers/qemu/include/hw/nvram/eeprom93xx.h`
- **Purpose:** Public API for 93xx EEPROM emulation lifecycle and bit-serial I/O interaction.
- **Important symbols/config:** Opaque `eeprom_t`; APIs for create/free/read/write and raw data access (`eeprom93xx_data`).
- **Dependencies:** Implicit `DeviceState` usage (from included contexts in callers).
- **Integration role:** Reusable component for devices that emulate Microwire-style EEPROM signaling (`eecs/eesk/eedi` inputs in write API).
- **Risks:** Timing/clock-edge behavior lives in implementation; direct data pointer exposure can bypass protocol constraints if misused.
- **Study notes:** Inspect write-state machine in implementation to confirm opcode/address handling and persistence behavior.

## `sources/virtualization-containers/qemu/include/hw/nvram/eeprom_at24c.h`
- **Purpose:** Helper constructors for AT24C I2C EEPROM devices.
- **Important symbols/config:** `at24c_eeprom_init()` and `at24c_eeprom_init_rom()` (with bounded init buffer requirement).
- **Dependencies:** I2C core (`hw/i2c/i2c.h`), returns `I2CSlave*`.
- **Integration role:** Board-level convenience API to realize EEPROM on an I2C bus with optional predefined contents.
- **Risks:** Caller must ensure `init_rom_size <= rom_size`; ownership/refcount semantics are “create + realize + drop reference” style.
- **Study notes:** Verify device properties set during init (page size/write behavior) in corresponding source file.

## `sources/virtualization-containers/qemu/include/hw/nvram/fw_cfg.h`
- **Purpose:** Main interface for QEMU `fw_cfg` firmware-configuration device (I/O, MMIO, DMA variants; item/file registry).
- **Important symbols/config:**  
  - Types: `FWCfgState`, `FWCfgIoState`, `FWCfgMemState`, data-generator interface `FWCfgDataGeneratorClass`.  
  - Core state: entry tables (`entries`, `entry_order`, `files`, `file_slots`), current selector/offset, DMA controls (`dma_enabled`, `dma_addr`, `dma_as`, `dma_iomem`), migration restore fields.  
  - APIs to add/modify scalar items (`i16/i32/i64`), strings, bytes, named files, callback-backed files, generator-backed files, and constructors (`fw_cfg_init_*`).
- **Dependencies:** QOM/sysbus, DMA/address-space, Linux fw_cfg header constants.
- **Integration role:** Central channel for passing firmware/boot metadata and blobs (ACPI tables, kernels/initrds, etc.) from machine model to guest firmware.
- **Risks:** Ownership rules differ by API (`linked NOT copied` vs copied); misuse can cause lifetime bugs. Callback files add side-effect surface. Migration-sensitive fields imply compatibility constraints.
- **Study notes:** Track which paths require little-endian conversion, how key allocation works for file entries, and where `fw_cfg_find()` is expected to succeed in machine init order.

## `sources/virtualization-containers/qemu/include/hw/nvram/fw_cfg_acpi.h`
- **Purpose:** ACPI glue API for exposing fw_cfg via DSDT.
- **Important symbols/config:** `fw_cfg_acpi_dsdt_add(Aml *scope, const MemMapEntry *fw_cfg_memmap)`.
- **Dependencies:** `exec/hwaddr.h`; also relies on AML/ACPI types declared elsewhere.
- **Integration role:** Hooks fw_cfg memory map into generated ACPI tables.
- **Risks:** Correct memmap details are essential; wrong AML exposure can break firmware OS discovery.
- **Study notes:** Review implementation to see expected `MemMapEntry` layout and whether function handles absent fw_cfg cleanly.

## `sources/virtualization-containers/qemu/include/hw/nvram/mac_nvram.h`
- **Purpose:** PowerMac NVRAM sysbus device model declaration.
- **Important symbols/config:** `MACIO_NVRAM_SIZE` default size hint, `MacIONVRAMState` fields (`size`, `it_shift`, `mem`, `data`, `blk`), formatter API `pmac_format_nvram_partition`.
- **Dependencies:** memory/sysbus + block backend.
- **Integration role:** Provides NVRAM storage and partition formatting for macio/PowerMac machine models.
- **Risks:** `it_shift` and size-dependent address behavior can cause guest-visible layout bugs; persistence through `blk` must align with in-memory `data`.
- **Study notes:** Inspect partition formatting routine and endian assumptions for Open Firmware compatibility.

## `sources/virtualization-containers/qemu/include/hw/nvram/npcm7xx_otp.h`
- **Purpose:** NPCM7xx OTP/fuse-array device interface and fixed geometry.
- **Important symbols/config:** 8192-bit array constants, named fuse offsets (`FUSTRAP`, calibration, derivative, GP fields), register count macro tied to vmstate versioning, state struct (`regs[]`, `array[]`), `npcm7xx_otp_array_write()` ECC-encoding API.
- **Dependencies:** sysbus + memory.
- **Integration role:** Emulates OTP regions used for boot straps/calibration and exposes register access path.
- **Risks:** Comment explicitly warns register-count changes require migration version bump; ECC write expansion (`len * 2`) can cause bounds bugs if unchecked.
- **Study notes:** Confirm ECC scheme and offset units (bytes/bits) in implementation; verify migration vmstate handling.

## `sources/virtualization-containers/qemu/include/hw/nvram/nrf51_nvm.h`
- **Purpose:** nRF51 non-volatile memory model (NVMC + FICR + UICR + flash region control).
- **Important symbols/config:** MMIO region split, NVMC register offsets/bit masks (`READY`, `CONFIG`, erase registers), `NRF51_UICR_FIXTURE_SIZE`, `flash_size` property, backing `storage`, runtime `config`.
- **Dependencies:** sysbus/QOM/memory regions.
- **Integration role:** Supports flash erase/program control semantics and fixed configuration/info registers in nRF51 SoC emulation.
- **Risks:** Erase/program mode gating (`WEN`/`EEN`) must match hardware sequencing; ignoring MPU/code-region behavior is documented model limitation.
- **Study notes:** Check which erase commands affect flash vs UICR and whether READY timing is instantaneous or modeled.

## `sources/virtualization-containers/qemu/include/hw/nvram/sun_nvram.h`
- **Purpose:** Defines Sun IDPROM header layout and initializer.
- **Important symbols/config:** `struct Sun_nvram` field layout; `Sun_init_header()` fills type/machine ID/MAC-derived hostid and XOR checksum over first 15 bytes.
- **Dependencies:** Uses `memcpy`/basic C types (expects including context to provide declarations).
- **Integration role:** Utility for populating Sun-style NVRAM identity block consumed by guest firmware/OS.
- **Risks:** Structure packing/layout assumptions are critical; checksum depends on exact byte ordering and field sizes.
- **Study notes:** Verify callers place struct at correct NVRAM offset (“end of NVRAM” per comment).

## `sources/virtualization-containers/qemu/include/hw/nvram/xlnx-bbram.h`
- **Purpose:** Xilinx BBRAM controller sysbus model declaration.
- **Important symbols/config:** `RMAX_XLNX_BBRAM` register-space bound, state includes IRQ, `blk` persistence, CRC padding config (`crc_zpads`), write-once/read-only flags (`bbram8_wo`, `blk_ro`), register arrays (`regs`, `regs_info`).
- **Dependencies:** block backend, sysbus, IRQ, register framework.
- **Integration role:** Emulates secure key storage/control register behavior with interrupt signaling.
- **Risks:** Security-related semantics (write-once, CRC policy) are easy to weaken if flags are mishandled; register index bounds tied to macro.
- **Study notes:** Inspect register descriptor setup to see which registers trigger IRQs and how backing store is synchronized.

## `sources/virtualization-containers/qemu/include/hw/nvram/xlnx-efuse.h`
- **Purpose:** Core reusable Xilinx eFuse object and utility APIs for bit/row access, CRC, and validation checks.
- **Important symbols/config:** `XlnxEFuse` fields (`fuse32`, `efuse_nr`, `efuse_size`, read-only bit masks), helpers: `xlnx_efuse_calc_crc`, `get_bit`, `set_bit`, `k256_check`, `tbits_check`, inline `xlnx_efuse_get_row` with assert bounds.
- **Dependencies:** block backend + qdev.
- **Integration role:** Backend storage/logic shared by higher-level controller frontends (e.g., Versal/ZynqMP).
- **Risks:** Bit-address math and row bounds are safety-critical; `set_bit` must preserve one-time-programmable semantics. Inline accessor returns 0 for null `fuse32`, potentially masking init issues.
- **Study notes:** Review initialization of `ro_bits` and `init_tbits` to understand enforcement of immutable/validation bits.

## `sources/virtualization-containers/qemu/include/hw/nvram/xlnx-versal-efuse.h`
- **Purpose:** Versal-specific eFuse controller + cache device definitions built on `XlnxEFuse`.
- **Important symbols/config:** Two QOM types (`xlnx-versal-efuse`, `xlnx-pmc-efuse-cache`), controller registers bound (`XLNX_VERSAL_EFUSE_CTRL_R_MAX`), IRQ, opaque lock property fields (`extra_pg0_lock_spec`, `extra_pg0_lock_n16`), API `xlnx_versal_efuse_read_row(..., bool *denied)`.
- **Dependencies:** sysbus/IRQ/register framework + shared `xlnx-efuse.h`.
- **Integration role:** Implements SoC-facing register protocol and cached read path while delegating fuse storage to common backend.
- **Risks:** Read-denial/write-only row behavior is security-sensitive; opaque lock spec implies runtime-config-driven policy that can be misconfigured.
- **Study notes:** Trace mapping between controller regs and backend bit addresses; confirm denied rows return zero as documented.

## `sources/virtualization-containers/qemu/include/hw/nvram/xlnx-zynqmp-efuse.h`
- **Purpose:** ZynqMP-specific eFuse sysbus controller declaration.
- **Important symbols/config:** `XLNX_ZYNQMP_EFUSE_R_MAX` very large register space (`0x10fc`), IRQ, shared `XlnxEFuse *efuse`, register arrays and metadata.
- **Dependencies:** sysbus/IRQ/register framework + `xlnx-efuse` backend.
- **Integration role:** Frontend MMIO controller exposing ZynqMP register map over common fuse storage logic.
- **Risks:** Large register map increases risk of sparse/undefined register behavior mismatches; backend/frontend consistency for permissions must be validated.
- **Study notes:** Compare register definitions in implementation against TRM offsets and verify interrupt behavior on protection violations.

