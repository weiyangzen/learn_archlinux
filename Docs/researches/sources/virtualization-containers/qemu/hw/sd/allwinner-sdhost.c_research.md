# Research: sources/virtualization-containers/qemu/hw/sd/allwinner-sdhost.c

Source group: `group-036322-5d08ddff9d43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/sd/Kconfig`
- **Purpose:** Defines build-time feature symbols for SD-related host controllers and shared SD stack.
- **Important symbols/config:** `SD` is the base feature; controller configs (`PL181`, `SSI_SD`, `SDHCI`, `SDHCI_PCI`, `CADENCE_SDHCI`) mostly `select` upstream requirements.
- **Dependencies:** `SSI_SD` depends on `SSI`; `SDHCI_PCI` depends on `PCI` and defaults on with `PCI_DEVICES`.
- **Integration role:** Governs which `hw/sd/*.c` units are included (paired with `meson.build` conditionals).
- **Risks/study notes:** Heavy use of `select` can force-enable transitive pieces; verify expected minimal builds and PCI/no-PCI matrix.

## `sources/virtualization-containers/qemu/hw/sd/allwinner-sdhost.c`
- **Purpose:** Emulates Allwinner SD host controller variants (sun4i/sun5i/sun50i incl. eMMC flavor).
- **Important symbols/config:** Large MMIO register map (`REG_SD_*`), IRQ bits (`SD_RISR_*`), command bits (`SD_CMDR_*`), DMA descriptor format/flags (`TransferDescriptor`, `DESC_STATUS_*`), per-SoC class knobs (`max_desc_size`, `is_sun4i`, `can_calibrate`).
- **Dependencies:** Uses SDBus (`sdbus_do_command`, `sdbus_read_data/write_data`), DMA memory API, QOM/sysbus, VM migration.
- **Integration role:** SysBus device with its own SD bus child; bridges guest MMIO command/data paths to generic SD card emulation in `sd.c`.
- **Risks/study notes:** Descriptor-chain safety depends on guest-provided `next` pointers; no obvious loop/iteration guard in DMA walk. Out-of-range accesses are logged but generally non-fatal. Variant-specific register behavior (`THLDC`, `SAMP_DL`) is a key compatibility axis.

## `sources/virtualization-containers/qemu/hw/sd/aspeed_sdhci.c`
- **Purpose:** Aspeed SDHCI wrapper/controller with up to 2 child SDHCI slots and Aspeed-specific top-level registers.
- **Important symbols/config:** Register offsets for capability shadows and IRQ status; `num-slots` property; per-generation `capareg` defaults in class init.
- **Dependencies:** Embeds/realizes slot devices, routes slot IRQs via GPIO inputs, exposes MMIO container.
- **Integration role:** SoC-level SD host front-end that multiplexes/augments generic SDHCI slots.
- **Risks/study notes:** Likely bug in `ASPEED_SDHCI_SDIO_248` write path: updates `slots[1].maxcurr` using `slots[0].maxcurr` as source. IRQ aggregation logic simply raises/lowers top IRQ based on per-slot bit updates, so edge behavior merits test coverage.

## `sources/virtualization-containers/qemu/hw/sd/bcm2835_sdhost.c`
- **Purpose:** Raspberry Pi BCM2835 native SD host controller emulation (non-SDHCI).
- **Important symbols/config:** BCM register map (`SDCMD`, `SDARG`, `SDHSTS`, `SDDATA`, etc.), command/status flags, EDM/FSM constants, 16-word FIFO behavior.
- **Dependencies:** SDBus command/data API, sysbus IRQ/MMIO, VMState.
- **Integration role:** Board-visible host device for Raspberry Pi machines, speaking directly to SD bus/card backend.
- **Risks/study notes:** FIFO under/overflow paths mostly soft-fail; interrupt/status transitions are tightly coupled to FIFO run loop and may be timing-sensitive for guest drivers.

## `sources/virtualization-containers/qemu/hw/sd/cadence_sdhci.c`
- **Purpose:** Cadence SDHCI wrapper: Cadence-specific HRS registers + embedded generic SDHCI slot register space.
- **Important symbols/config:** HRS register semantics (`HRS00` SW reset auto-clear behavior, `HRS04` ACK emulation, `HRS06` tune-up clear), SRS base at `0x200`.
- **Dependencies:** Uses child `TYPE_SYSBUS_SDHCI`, shared SDHCI internals, VMState.
- **Integration role:** Composes vendor front-end with standard SDHCI engine; passes IRQ and `sd-bus` outward.
- **Risks/study notes:** Minimal behavioral emulation for PHY/control side; software expecting deeper vendor-specific effects may not be fully satisfied.

## `sources/virtualization-containers/qemu/hw/sd/core.c`
- **Purpose:** Core SD bus glue layer (`SDBus`) between host controllers and SD/eMMC card devices.
- **Important symbols/config:** Bus helpers (`sdbus_do_command`, data read/write, line state, insert/readonly setters), card reparenting helper.
- **Dependencies:** QOM bus/child model, SD card class callbacks in `sd.c`, trace framework.
- **Integration role:** Central API used by all host controllers (`pl181`, `allwinner`, `bcm2835`, etc.) to interact with card model uniformly.
- **Risks/study notes:** `sdbus_read_data()` traces after `length` is decremented to zero, so dump likely loses payload visibility. Reparenting bypasses user-hotplug path by design; migration/hotplug assumptions should be reviewed carefully.

## `sources/virtualization-containers/qemu/hw/sd/meson.build`
- **Purpose:** Build wiring for SD subsystem sources under feature flags.
- **Important symbols/config:** Maps `CONFIG_*` to compilation units (`sd.c`, `core.c`, controllers, PCI flavor).
- **Dependencies:** Consumes Kconfig-generated config symbols.
- **Integration role:** Ensures base `sd.c/core.c` only build with `CONFIG_SD`, and SoC controller files only when relevant machine/SoC configs are enabled.
- **Risks/study notes:** Feature skew risk if Kconfig and meson conditionals diverge; keep both in sync when adding controllers.

## `sources/virtualization-containers/qemu/hw/sd/npcm7xx_sdhci.c`
- **Purpose:** NPCM7xx SDHCI wrapper exposing extra NPCM register window over generic SDHCI.
- **Important symbols/config:** Read-only `PRSTVALS_*` words, RW `BOOTTOCTRL`, strict access validator via `.valid.accepts`.
- **Dependencies:** Embedded `TYPE_SYSBUS_SDHCI`, overlay MMIO container, VMState for NPCM-only register.
- **Integration role:** Adds SoC-specific register behavior while delegating core protocol/data transfer to generic SDHCI.
- **Risks/study notes:** Only narrow vendor register subset emulated; unknown-register accesses logged as guest errors. Overlap mapping precedence (`add_subregion_overlap`) is important to preserve NPCM semantics.

## `sources/virtualization-containers/qemu/hw/sd/omap_mmc.c`
- **Purpose:** Legacy OMAP on-chip MMC/SD host emulation with 16-bit register interface and optional DMA signaling GPIOs.
- **Important symbols/config:** Internal transfer state (`transfer`, `ddir`, FIFO/blk counters), response-type enums, command parser (`omap_mmc_command`), FIFO level IRQ/DMA thresholds.
- **Dependencies:** SDBus byte-level I/O, OMAP clock/type headers, sysbus IRQ/MMIO.
- **Integration role:** Board-level host controller for OMAP machines, directly driving SD card model over SD bus.
- **Risks/study notes:** Uses some `printf` paths and partial unimplemented modes (big-endian, non-default modes); this can create noisy logs and behavior gaps. Data path is byte/word mixed and easy to regress without targeted transfer tests.

## `sources/virtualization-containers/qemu/hw/sd/pl181.c`
- **Purpose:** Arm PrimeCell PL181 MMC interface emulation.
- **Important symbols/config:** PL181 command/data/status bit definitions, dual IRQ masks, 16-word FIFO, Linux driver compatibility workaround (`linux_hack` deferred FIFO behavior).
- **Dependencies:** SDBus APIs, sysbus/MMIO/IRQ, VM migration, bus callbacks for inserted/readonly GPIO outputs.
- **Integration role:** Classic ARM platform SD host; exports custom bus type (`pl181-bus`) derived from `TYPE_SD_BUS`.
- **Risks/study notes:** Intentional Linux-specific FIFO timing hack is fragile but compatibility-critical. Interrupt mode/pending command paths are marked unimplemented.

## `sources/virtualization-containers/qemu/hw/sd/sd.c`
- **Purpose:** Main SD/SDHC/SPI/eMMC card emulation, including protocol state machine, command decoding, data transfer, CSD/CID/SCR/OCR handling, write-protect, erase, and RPMB auth flows.
- **Important symbols/config:** `SDState`, protocol tables (`sd_proto_spi`, `sd_proto_sd`, `sd_proto_emmc`), state enums, command handlers (`sd_cmd_*`, `sd_acmd_*`, `emmc_cmd_*`), VMState subsections (OCR timer, eMMC ext_csd, RPMB), device properties (`drive`, `spec_version`, boot/RPMB/auth key).
- **Dependencies:** Block backend, timer framework, crypto HMAC (RPMB), SD bus class interface, QOM properties/migration.
- **Integration role:** Backend card model consumed by all SD host controllers via `core.c` SDBus abstraction.
- **Risks/study notes:** Complex state machine with many command-specific transitions; high regression surface. `sd_req_crc_validate()` currently short-circuits with `return 0`, effectively disabling CRC checking. Multi-block and RPMB flows rely on strict sequencing; targeted tests around partition access and counter/auth failures are essential.

## `sources/virtualization-containers/qemu/hw/sd/sdhci-internal.h`
- **Purpose:** Internal SDHCI register/bitfield definitions plus shared constants and helper declarations for SDHCI-family implementations.
- **Important symbols/config:** Full SDHCI register map (`SDHC_*`), bit masks/`FIELD(...)` macros, default capability value (`SDHC_CAPAB_REG_DEFAULT`), common property macro `DEFINE_SDHCI_COMMON_PROPERTIES`.
- **Dependencies:** `registerfields.h`, VMState declaration external, used by generic SDHCI and vendor wrappers.
- **Integration role:** Canonical contract for consistent SDHCI emulation behavior across `sdhci.c`, `cadence_sdhci.c`, `npcm7xx_sdhci.c`, `sdhci-pci.c`, etc.
- **Risks/study notes:** Any register-definition mismatch affects multiple devices; treat as shared ABI surface and validate against spec revisions when extending.

## `sources/virtualization-containers/qemu/hw/sd/sdhci-pci.c`
- **Purpose:** PCI transport for generic SDHCI controller.
- **Important symbols/config:** PCI IDs/class fields, BAR0 MMIO registration, IRQ allocation, common SDHCI properties via `DEFINE_SDHCI_COMMON_PROPERTIES`.
- **Dependencies:** Generic SDHCI core init/realize/unrealize helpers, PCI infra.
- **Integration role:** Exposes SDHCI as a conventional PCI device (`TYPE_PCI_SDHCI`) for PC/virt environments.
- **Risks/study notes:** Realize path is cleanly guarded by `errp`; ensure consistent teardown ordering (`free_irq` + common unrealize/uninit) when extending device state.

