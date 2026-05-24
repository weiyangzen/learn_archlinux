# Research: sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-blkdev.c

Source group: `group-036552-cd5d766e53f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/Makefile`
- **Purpose:** Builds `s390-ccw` firmware image (`s390-ccw.img`) plus local static `libc.a`/`libnet.a` from SLOF sources.
- **Important symbols/config:** `OBJECTS`, `EXTRA_CFLAGS` (freestanding/PIE/no-std), `EXTRA_LDFLAGS` (`-static-pie -nostdlib`), `config-cc.mak` compiler feature probing, `GIT_SUBMODULES=roms/SLOF`.
- **Dependencies:** `config-host.mak`, SLOF submodule (`roms/SLOF`), toolchain (`CC`, `AR`, `STRIP`), QEMU scripts for submodule update.
- **Integration role:** Defines firmware build contract used by QEMU pc-bios pipeline and ensures embedded runtime pieces are linked in.
- **Risks:** Tight coupling to SLOF layout/toolchain flags; fallback warning-only probing may hide capability mismatches; static freestanding build makes ABI/tool mismatch failures subtle.
- **Study notes:** Trace generated `config-cc.mak`; inspect how `TARGET_PREFIX`/quiet rules affect CI logs and debugability.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/bootmap.c`
- **Purpose:** Core zIPL bootmap interpreter for s390 firmware: boots from ECKD DASD, SCSI program tables, ISO9660 El Torito, and network handoff via `netmain()`.
- **Important symbols/config:** `zipl_load()`, `ipl_eckd*()`, `ipl_scsi()`, `ipl_iso_el_torito()`, `load_eckd_segments()`, `zipl_run()`, scratch buffers (`sec`, `_bprs`, `_s2`), magic constants (`ZIPL`, `VOL1`, `EL TORITO`, Linux s390 signature).
- **Dependencies:** `virtio_*` block APIs/geometry, menu APIs (`menu_get_*`), jump APIs (`write_reset_psw`, `jump_to_IPL_code`, `jump_to_low_kernel`), byte-swap helpers, bootmap structs from `bootmap.h`.
- **Integration role:** Main second-stage loader logic after device setup in `main.c`; chooses media scheme and transfers control to guest PSW/kernel.
- **Risks:** Many format heuristics/fallbacks (LD-IPL->CCW retry, guessed DASD geometry, ISO detection) can mis-detect media; heavy pointer arithmetic on packed on-disk structs; limited secure-boot support (signature entries skipped).
- **Study notes:** Follow call flow from `zipl_load()` per device type, then drill into one path at a time (ECKD first, then SCSI, then ISO).

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/bootmap.h`
- **Purpose:** Declares on-disk/in-memory structures and constants for zIPL boot records, tables, scripts, ECKD/LDL/CDL, ISO9660/El Torito parsing, and helpers.
- **Important symbols/config:** `BootMapPointer`, `BootInfo`, `BootMapScript*`, `ScsiMbr`, `XEckdMbr`, `IplVolumeLabel`, `Iso*` structs, sentinel block numbers, magic constants.
- **Dependencies:** Uses `s390-ccw.h`/`virtio.h` types and utilities; directly consumed by `bootmap.c`.
- **Integration role:** Binary interface contract between firmware and media metadata formats (zIPL + ISO).
- **Risks:** Packed structs + endianness assumptions are fragile; `magic_match` uses 32-bit compare (alignment/endian sensitivity); silent truncation helper `iso_733_to_u32`.
- **Study notes:** Validate each struct against producer specs (zIPL/Linux/ISO) when changing fields; keep packing/alignment invariants explicit.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/bswap.h`
- **Purpose:** Local byte-swap primitives (`bswap16/32/64`) for endian conversion.
- **Important symbols/config:** Inline pure bit-twiddling functions used across virtio-pci and ISO paths.
- **Dependencies:** Standard fixed-width integer types.
- **Integration role:** Central endian shim for little-endian protocol fields on big-endian s390 firmware.
- **Risks:** None complex, but misuse (double swap/no swap) causes hard-to-debug protocol failures.
- **Study notes:** Audit call sites by transport: CCW paths mostly BE-native, PCI/ISO fields frequently LE/on-disk.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/cio.c`
- **Purpose:** Implements s390 channel I/O execution helpers (`do_cio`) with retry/sense handling and diagnostics.
- **Important symbols/config:** `enable_mss_facility`, `enable_subchannel`, `cu_type`, `basic_sense`, internal `__do_cio`, IRB/sense pretty-printers.
- **Dependencies:** Inline assembly ops and structs from `cio.h`, interrupt wait (`consume_io_int`), pointer helpers.
- **Integration role:** Foundational I/O executor used by DASD IPL and virtio-ccw command paths.
- **Risks:** Diagnostic helpers build strings via `strcat` into uninitialized buffers (`msgline`), which is UB; retry policy is fixed and may mask persistent errors until late.
- **Study notes:** Prioritize fixing/validating string-buffer initialization in debug print paths before deeper functional changes.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/cio.h`
- **Purpose:** Channel subsystem data structures, constants, CCW/ORB layouts, sense formats, and inline wrappers for s390 I/O instructions.
- **Important symbols/config:** `SubChannelId`, `Schib`, `Ccw0/Ccw1`, `CmdOrb`, `Irb`, status-bit macros, `stsch/msch/tsch/ssch/chsc/tpi`.
- **Dependencies:** s390 ISA support in assembler, global errno-style constants from broader code.
- **Integration role:** Low-level hardware/virt interface boundary for all CCW-based boot operations.
- **Risks:** Bitfield layout/packing is compiler/ABI sensitive; inline asm constraints must stay exact.
- **Study notes:** Treat this as architecture ABI; verify with PoO docs when modifying bitfields or instruction wrappers.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/clp.c`
- **Purpose:** Implements CLP PCI service commands: list functions and enable function handle.
- **Important symbols/config:** `clp_pci`, `find_pci_function`, `enable_pci_function`, resume-token iteration with `PCI_MAX_FUNCTIONS` cap.
- **Dependencies:** `clp.h`/`s390-pci-clp.h` structures and CLP instruction.
- **Integration role:** Entry point for PCI IPL path in `main.c` and virtio-pci initialization.
- **Risks:** Minimal response-code checks (`rsp == 0x0010`) only; limit accounting may still miss malformed pagination edge cases.
- **Study notes:** Map command codes (`0x02`, `0x05`) to CLP spec for maintainability.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/clp.h`
- **Purpose:** CLP PCI interface declarations and includes.
- **Important symbols/config:** `clp_pci`, `find_pci_function`, `enable_pci_function`, packed macro fallback.
- **Dependencies:** `<s390-pci-clp.h>`.
- **Integration role:** Thin header shared by `clp.c`, `pci.c`, `virtio-pci.c`, `main.c`.
- **Risks:** Depends on external header ABI stability.
- **Study notes:** Keep this header minimal; avoid duplicating CLP struct definitions here.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/dasd-ipl.c`
- **Purpose:** Specialized IPL flow for real DASD via vfio-ccw, including IPL1/IPL2 channel-program manipulation.
- **Important symbols/config:** `dasd_ipl`, prefix swapping helpers, `dynamic_cp_fixup`, `ipl1_fixup`, `run_dynamic_ccw_program`.
- **Dependencies:** `do_cio` from CIO, lowcore/prefix controls in `s390-arch.h`, helper pointer casts.
- **Integration role:** Selected in `main.c` for non-virtio DASD CU types (`3990/2107`).
- **Risks:** Self-modifying CCW chains and low-memory hardcoded addresses are brittle; heuristics in `dynamic_cp_fixup` may fail on unexpected zIPL-generated programs.
- **Study notes:** Read alongside `docs/devel/s390-dasd-ipl.rst` (mentioned in comments) before modifying logic.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/dasd-ipl.h`
- **Purpose:** Declaration for `dasd_ipl`.
- **Important symbols/config:** `int dasd_ipl(SubChannelId schid, uint16_t cutype);`
- **Dependencies:** Types from included global headers via translation units.
- **Integration role:** Interface between `main.c` boot selection and DASD IPL implementation.
- **Risks:** None standalone.
- **Study notes:** Keep signature synchronized with callers and error semantics.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/helper.h`
- **Purpose:** Small utility helpers for pointer conversion and time-based yield/sleep.
- **Important symbols/config:** `ptr2u32`, `u32toptr`, `yield`, `sleep`.
- **Dependencies:** `s390-time.h`, `IPL_assert`.
- **Integration role:** Shared safety/casting glue across most modules.
- **Risks:** `ptr2u32` hard-asserts on >4G addresses; correct for this firmware model but important constraint.
- **Study notes:** If memory model expands, this header is one of the first required refactor points.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/iplb.h`
- **Purpose:** IPL parameter block management and IPL chain progression helpers.
- **Important symbols/config:** globals `qipl`, `iplb`, `have_iplb`; `store_iplb`, `set_iplb`, `load_next_iplb`.
- **Dependencies:** `qipl.h`, diag `0x308` semantics.
- **Integration role:** Drives multi-device boot attempts in `main.c` and re-IPL metadata update in `jump2ipl.c`.
- **Risks:** Direct memory copy of chained IPLBs assumes strict layout/valid hypervisor-provided pointers.
- **Study notes:** Verify chain invariants (`chain_len`, `next_iplb`) when debugging boot-order issues.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/jump2ipl.c`
- **Purpose:** Final control-transfer logic to guest IPL target with reset-PSW handling and IPLB writeback.
- **Important symbols/config:** `jump_to_IPL_code`, `jump_to_low_kernel`, `write_reset_psw`, `RESET_PSW` trampoline strategy.
- **Dependencies:** lowcore/IPLB globals, `write_subsystem_identification`, diag reset call (`0x308`), Linux `S390EP` signature check.
- **Integration role:** Unified handoff endpoint called by disk/network/ISO loaders.
- **Risks:** Manipulates PSW at address 0 and reset flow; subtle corruption/order bugs can hard-hang guest.
- **Study notes:** Track two modes: direct PSW-at-zero boot vs explicit entry-point jump via trampoline.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/main.c`
- **Purpose:** Top-level firmware control loop: setup, parse IPL parameters/loadparm, discover boot device, dispatch boot method.
- **Important symbols/config:** `main`, `boot_setup`, `find_boot_device`, `probe_boot_device`, `ipl_ccw_device`, `ipl_pci_device`, `loadparm_str`.
- **Dependencies:** CIO, virtio (ccw/scsi/pci), DASD IPL, CLP, menu/IPLB, SCLP.
- **Integration role:** Orchestrator for entire boot firmware, including fallback probing across SSIDs/subchannels.
- **Risks:** Global mutable state (`cutype`, `blk_schid`, `vdev`) and multi-path retries make flow reasoning complex; wrong device typing can send to incorrect loader path.
- **Study notes:** Build a state diagram from `copy_qipl()` through `while (have_iplb)` for debugging.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/menu.c`
- **Purpose:** Interactive boot menu input/selection for enumerated and zIPL-provided entries.
- **Important symbols/config:** `menu_get_boot_index`, `menu_get_zipl_boot_index`, `menu_get_enum_boot_index`, `menu_set_parms`, clock-comparator timeout handling.
- **Dependencies:** SCLP read/write masks, TOD clock helpers, loadparm/menu flags.
- **Integration role:** Optional user-selection layer invoked by bootmap and network pxelinux paths.
- **Risks:** Input parsing is minimal (numeric only); timeout/int handling depends on lowcore interrupt code correctness.
- **Study notes:** Distinguish two menu sources: synthesized enumeration vs parsed zIPL banner entries.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/netmain.c`
- **Purpose:** Network boot path for virtio-net: DHCP(v4/v6), TFTP fetch, pxelinux/.INS parsing, kernel+initrd placement.
- **Important symbols/config:** `netmain`, `net_init`, `dhcp`, `tftp_load`, `net_try_pxelinux_cfg`, `load_kernel_with_initrd`, UUID via `stsi`.
- **Dependencies:** SLOF net libs (`dhcp`, `tftp`, `pxelinux`, IP stacks), virtio-net driver, menu API, time helpers.
- **Integration role:** Called from bootmap when device type is network and from overall boot flow for net IPL.
- **Risks:** Writes command line/initrd pointers to fixed memory addresses; filename handling uses `strncpy` patterns requiring care; many protocol error branches.
- **Study notes:** For failures, split debugging into link bring-up, DHCP options, and file retrieval/parser stages.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/pci.c`
- **Purpose:** Low-level s390 PCI load/store instruction wrappers and typed read/write API.
- **Important symbols/config:** `pcilg`, `pcistg`, `pci_read`, `pci_write`, `ZPCI_CREATE_REQ`.
- **Dependencies:** CLP-derived function handles, s390 PCI instruction support, `pci.h`.
- **Integration role:** Transport primitive used by virtio-pci configuration and queue setup.
- **Risks:** Strict length constraints (1/2/4/8 bytes); status/cc decoding errors propagate as opaque I/O failures.
- **Study notes:** Keep request encoding and status extraction aligned with architecture docs.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/pci.h`
- **Purpose:** PCI helper constants/types and API declarations for s390 firmware PCI access.
- **Important symbols/config:** `ZPCI_CREATE_REQ`, `union register_pair`, config offsets (`PCI_CMD_REG`, `PCI_CAPABILITY_LIST`), `PCI_BUS_MASTER_MASK`.
- **Dependencies:** `clp.h`, stdint/bool.
- **Integration role:** Shared contract for `pci.c` and `virtio-pci.c`.
- **Risks:** `register_pair` relies on compiler support for `unsigned __int128`.
- **Study notes:** Confirm endian/bit placement when porting toolchains.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/s390-arch.h`
- **Purpose:** Core s390 architectural structs/macros (PSW, lowcore map, prefix operations).
- **Important symbols/config:** `PSW`, `PSWLegacy`, PSW mask constants, `LowCore`, `set_prefix`, `store_prefix`, `S390EP`.
- **Dependencies:** Hardware-defined layout; used broadly across boot/control-transfer code.
- **Integration role:** ABI anchor for exception/interrupt/boot state interactions.
- **Risks:** Any struct layout drift breaks architecture contract catastrophically.
- **Study notes:** Treat offsets/comments as spec-derived; validate with static asserts when adding fields.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/s390-ccw.h`
- **Purpose:** Global firmware umbrella header: base types, error codes, shared APIs, debug/panic/assert helpers.
- **Important symbols/config:** `EIO/ENODEV/EINVAL` local codes, `MAX_BOOT_ENTRIES`, `panic`, `IPL_assert`, `ebcdic_to_ascii`, cross-module declarations.
- **Dependencies:** `cio.h`, `iplb.h`, std headers.
- **Integration role:** Central compile-time contract tying all modules together.
- **Risks:** Custom errno values and global declarations can diverge from external expectations if reused beyond firmware scope.
- **Study notes:** Good first file to understand module boundaries and exported entry points.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/s390-time.h`
- **Purpose:** Tiny time abstraction via `stck`.
- **Important symbols/config:** `get_clock`, `get_time_ms`, `get_time_seconds`.
- **Dependencies:** s390 clock instruction.
- **Integration role:** Used for polling timeouts (menus, virtio wait, sleeps).
- **Risks:** Assumes stable clock semantics and simple conversion shifts.
- **Study notes:** Keep unit assumptions consistent (`bit 51` comment drives conversion).

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/sclp.c`
- **Purpose:** SCLP console/event access: output, input, loadparm retrieval, mask setup.
- **Important symbols/config:** `_sccb` page buffer, `sclp_service_call`, `sclp_setup`, `write`, `sclp_read`, `sclp_get_loadparm_ascii`, `ebc2asc` table.
- **Dependencies:** `sclp.h`, interrupt consumer `consume_sclp_int`.
- **Integration role:** Console/logging and user input backbone for menu + diagnostics.
- **Risks:** Shared static SCCB buffer reused across operations (not reentrant by design); limited response-code handling.
- **Study notes:** Understand SCCB layout from `sclp.h` before extending input/output paths.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/sclp.h`
- **Purpose:** SCLP command/response constants and SCCB/event structure definitions.
- **Important symbols/config:** command codes, response codes, `SCCBHeader`, `WriteEventMask`, `WriteEventData`, `ReadEventData`, masks.
- **Dependencies:** `LOADPARM_LEN` from global headers.
- **Integration role:** ABI spec surface for `sclp.c` and menu/input paths.
- **Risks:** Contains duplicated macro definitions for read/write event commands (benign but noisy).
- **Study notes:** Keep packed layouts exact; these are wire-format structures.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/scsi.h`
- **Purpose:** SCSI CDB/sense/inquiry/read-capacity structure and helper definitions for virtio-scsi boot logic.
- **Important symbols/config:** sense/key macros, inquiry/read/report-luns CDB structs, `make_lun`, `scsi_cdb_status_msg`, `scsi_cdb_asc_msg`.
- **Dependencies:** `s390-ccw.h` helpers (`fill_hex_val`), packed struct expectations.
- **Integration role:** Protocol model consumed by `virtio-scsi.c`.
- **Risks:** Endianness and packed fields require careful conversion at use sites; helper strings are static shared buffers.
- **Study notes:** Pair with `virtio-scsi.c` to see which fields are actually interpreted vs pass-through.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/start.S`
- **Purpose:** Earliest firmware entry: set stack, clear BSS, install wait PSWs, and jump to C `main`; also interrupt consumption stubs.
- **Important symbols/config:** `_start`, `disabled_wait`, `consume_sclp_int`, `consume_io_int`, PSW constants/data, BSS clear loop.
- **Dependencies:** linker symbols (`__bss_start`, `_end`), lowcore offsets.
- **Integration role:** Runtime bootstrap before any C-level infrastructure exists.
- **Risks:** Hardcoded lowcore offsets and control register bit ops are architecture-critical.
- **Study notes:** Essential for diagnosing early boot hangs before console works.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-blkdev.c`
- **Purpose:** Block-device read path abstraction for virtio-blk/virtio-scsi plus guessed geometry handling.
- **Important symbols/config:** `virtio_read_many`, `virtio_load_direct`, `virtio_assume_iso9660`, `virtio_assume_eckd`, geometry/block-size getters.
- **Dependencies:** vring operations from virtio core, virtio-ccw/pci setup functions, bswap helpers.
- **Integration role:** Shared storage access layer used heavily by bootmap code.
- **Risks:** Geometry guessing can alter block interpretation; mixed device backends share same API with different semantics.
- **Study notes:** Track `blk_factor` and `virtio_sector_adjust` to avoid off-by-factor read bugs.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-ccw.c`
- **Purpose:** Virtio-over-CCW transport setup and command execution (sense-id, feature negotiation, vq setup, notify/reset).
- **Important symbols/config:** `virtio_ccw_setup`, `virtio_ccw_is_supported`, `run_ccw`, `virtio_ccw_run`, `drain_irqs_ccw`, `kvm_hypercall`.
- **Dependencies:** CIO `do_cio`, ccw command macros, vring core, bswap.
- **Integration role:** Primary virtio path for CCW and QEMU_SCSI IPL types.
- **Risks:** Depends on exact ccw command sequencing/status transitions; loop in `drain_irqs_ccw` is atypical and sensitive to `tsch` behavior.
- **Study notes:** Validate transport assumptions against virtio spec section cited in comments.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-ccw.h`
- **Purpose:** Declarations for virtio-ccw transport helpers.
- **Important symbols/config:** `virtio_ccw_setup/reset/run/notify/is_supported`, `drain_irqs_ccw`.
- **Dependencies:** shared `VDev`/`SubChannelId` types.
- **Integration role:** Link layer header used by virtio core and device-specific modules.
- **Risks:** Comment says `blk_schid` external from `main.c` though symbol is static there (header stale artifact risk).
- **Study notes:** Clean up stale declarations during refactors to avoid misleading APIs.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-net.c`
- **Purpose:** Minimal virtio-net data plane for bootloader sockets (`send`/`recv`) and queue initialization.
- **Important symbols/config:** `virtio_net_init`, `send`, `recv`, RX buffer prepost count `64`, queue IDs `VQ_RX/VQ_TX`.
- **Dependencies:** virtio core/ccw setup, ethernet stack expectations (`ETH_MTU_SIZE`), helper/yield.
- **Integration role:** Underpins network boot protocols in `netmain.c`.
- **Risks:** RX buffers allocated with `malloc` and never freed (acceptable for firmware lifetime); blocking/polling behavior may affect responsiveness.
- **Study notes:** Confirm `send/recv` ABI assumptions match included SLOF network libraries.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-pci.c`
- **Purpose:** Virtio modern PCI transport support on s390: capability discovery, feature negotiation, queue wiring, notify/reset.
- **Important symbols/config:** global caps (`c_cap/d_cap/n_cap`), `virtio_pci_setup`, `virtio_pci_read_pci_cap_config`, `vpci_*` read/write wrappers.
- **Dependencies:** `pci.c` low-level ops, CLP-enabled function handles, byte swap helpers, virtio core structs.
- **Integration role:** Enables PCI IPL path for virtio block devices.
- **Risks:** Capability traversal is minimally defensive; global mutable cap state could complicate future multi-device contexts.
- **Study notes:** Verify all common config offsets against virtio 1.x modern PCI spec when extending to more device types.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-pci.h`
- **Purpose:** Constants and function declarations for virtio modern PCI config space/capabilities.
- **Important symbols/config:** `VPCI_CAP_*`, common config offsets (`VPCI_C_OFFSET_*`), `VirtioPciCap`.
- **Dependencies:** shared `VDev`/stdint definitions.
- **Integration role:** Spec mapping layer used by `virtio-pci.c`.
- **Risks:** Offset drift vs spec revisions directly breaks transport setup.
- **Study notes:** Keep comments tied to spec version used in implementation.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-scsi.c`
- **Purpose:** Virtio-scsi boot protocol implementation: discover target/LUN, run SCSI commands, read sectors, determine media type/capacity.
- **Important symbols/config:** `virtio_scsi_setup_device`, `virtio_scsi_setup`, `virtio_scsi_read_many`, request/response globals (`req`,`resp`), command helpers (`scsi_inquiry`, `scsi_read_10`, `scsi_read_capacity`).
- **Dependencies:** virtio core/ccw transport, SCSI structs/helpers, time/sleep utilities.
- **Integration role:** Storage backend for SCSI IPL and for block-reading API dispatch in `virtio-blkdev.c`.
- **Risks:** Uses shared static buffers/state (single-thread assumption); numerous protocol branches and response checks can fail subtly across emulation variants.
- **Study notes:** Start with `virtio_scsi_setup()` handshake path before read path debugging.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio-scsi.h`
- **Purpose:** Virtio-scsi constants, queue IDs, cmd req/resp structs, helper predicates.
- **Important symbols/config:** `VIRTIO_SCSI_*` sizes/status, `VR_REQUEST` queue id, `virtio_scsi_response_ok`.
- **Dependencies:** `virtio.h`, `scsi.h`.
- **Integration role:** Shared protocol interface for `virtio-scsi.c` and callers.
- **Risks:** Packed struct layout and fixed sense/cdb sizes must match device config checks.
- **Study notes:** Keep this in sync with runtime validation in `virtio_scsi_setup_device`.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio.c`
- **Purpose:** Core virtio framework: global `VDev`, vring init/send/poll/wait, dispatch to CCW/PCI transports.
- **Important symbols/config:** `virtio_get_device`, `vring_init`, `vring_send_buf`, `vr_poll`, `vring_wait_reply`, `virtio_reset`, `be_ipl`.
- **Dependencies:** transport modules (`virtio-ccw`, `virtio-pci`), time/yield, bswap.
- **Integration role:** Central abstraction consumed by all virtio device-specific code.
- **Risks:** Endianness handling in rings is transport-dependent; subtle bug in `vring_notify` switch fallthrough for PCI/default path behavior should be reviewed.
- **Study notes:** Understand descriptor lifecycle (`next_idx`, `used_idx`) to debug stuck I/O.

## FILE: `sources/virtualization-containers/qemu/pc-bios/s390-ccw/virtio.h`
- **Purpose:** Master virtio type/constant/API header (rings, device config structs, VDev state, shared helpers).
- **Important symbols/config:** `VDev`, `VRing*`, virtio status bits, block/scsi/net config structs, guessed disk nature, block size constants.
- **Dependencies:** `s390-ccw.h` and transport/device modules.
- **Integration role:** Shared contract across virtually all bootloader modules touching I/O.
- **Risks:** Large cross-cutting header increases coupling; mistakes in struct fields ripple across many modules.
- **Study notes:** Use this as the map of global virtio state fields and where each is initialized/consumed.

