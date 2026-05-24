# Research: sources/graphics/xserver/hw/xfree86/int10/xf86int10module.c

Source group: `group-022390-cba64dda6ef3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/INT10.HOWTO`
- **Purpose:** Design/porting guide for the INT10 module that soft-boots VGA BIOS and executes real-mode BIOS interrupts for XFree86/Xorg drivers.
- **Important symbols/config:** Core API contract (`xf86InitInt10`, `xf86ExecX86int10`, page alloc/free, `xf86FreeInt10`), init record fields (`xf86Int10InfoRec`), and porting hooks (`MapCurrentInt10`, `xf86Int10ExecSetup`, memory/PIO access macros in `defines.h`).
- **Dependencies:** Assumes either vm86 or x86 emulator backend, platform-specific legacy memory mapping, PCI ROM access, and VGA legacy locking.
- **Integration role:** Defines the behavioral expectations implemented across `generic.c`, `helper_exec.c`, `helper_mem.c`, and emulator backends.
- **Risks:** Marked “PRELIMINARY” and “largely untested”; many assumptions around BIOS layout, interrupt vectors, and low-memory mapping can fail on non-PC or modern firmware stacks.
- **Study notes:** Read this first, then map each described hook to concrete implementations in `generic.c` + `xf86x86emu.c`/vm86 backend.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/generic.c`
- **Purpose:** Generic INT10 environment setup: allocates synthetic 1MB memory image, maps VRAM/legacy I/O, loads BIOS images, warm-boots VBIOS, and provides memory access callbacks.
- **Important symbols/config:** `genericInt10Priv`, `genericMem`, `xf86ExtendedInitInt10`, `MapVRam/UnmapVRam`, `xf86Int10AllocPages/FreePages`, memory macros (`V_ADDR*`, `VRAM*`), `_PC` vs non-`_PC` branches.
- **Dependencies:** `xf86` entity/screen APIs, `libpciaccess` legacy mapping + ROM reads, `helper_mem` utilities (`reset_int_vect`, `set_return_trap`, etc.), and execution backend via `xf86ExecX86int10`.
- **Integration role:** This is the concrete allocator/mapper behind the abstract API in `xf86int10.h`; runtime memory callbacks are consumed by emulator code.
- **Risks:** Error handling around failed PCI mapping is limited; global `sysMem` is shared; and `write_w`/`write_l` perform fast-path writes then byte writes unconditionally on little-endian, which can duplicate MMIO side effects.
- **Study notes:** Track address regions (`V_RAM`, `V_BIOS`, `SYS_BIOS`) carefully; understanding macro-based address translation is key to debugging BIOS execution issues.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/helper_exec.c`
- **Purpose:** Execution-time helpers: register setup/teardown, generic interrupt trampoline, stack helpers, port I/O emulation, PCI config mechanism #1 emulation, debug dumps, and legacy VGA lock/unlock.
- **Important symbols/config:** `setup_int`, `finish_int`, `run_bios_int`, `x_in*/x_out*`, `port_rep_*`, `pciCfg1*`, `LockLegacyVGA`, `xf86Int10SaveRestoreBIOSVars`; debug toggles (`PRINT_PORT`, `DEBUG_IO_TRACE`).
- **Dependencies:** Register macros from backend headers, memory callbacks (`MEM_*`), `Int10Current` global, `libpciaccess` I/O/config APIs, and OS signal blocking helpers.
- **Integration role:** Shared execution substrate used by both x86emu and vm86 styles; centralizes BIOS-visible hardware behavior.
- **Risks:** Heavy reliance on global mutable state (`Int10Current`, `PciCfg1Addr`), partial hardware emulation (timer/ports), and many fallbacks that silently pass through to host I/O.
- **Study notes:** For BIOS call bugs, inspect `run_bios_int` push/vector mechanics first, then port handlers for missing device semantics.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/helper_mem.c`
- **Purpose:** Memory/environment helper layer plus option parsing (`NoINT10`, `InitPrimary`), BIOS signature checks, interrupt vector setup/reset, and return trap setup.
- **Important symbols/config:** `setup_int_vect`, `setup_system_bios`, `reset_int_vect`, `set_return_trap`, `xf86HandleInt10Options`, `int10_check_bios`, `xf86int10GetBiosSegment`.
- **Dependencies:** `xf86` option/entity APIs, memory macros via `xf86int10.h`, and checksum helper from `helper_exec.c`.
- **Integration role:** Supplies policy and bootstrapping helpers used during `xf86ExtendedInitInt10` in `generic.c`.
- **Risks:** Synthetic BIOS/vector data is intentionally minimal; checksum failures are logged but not fatal; stack segment allocation assumes allocator correctness and contiguous layout.
- **Study notes:** Distinguish `_PC` vs non-`_PC` paths; many subtle behavior differences come from these compile-time branches.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/meson.build`
- **Purpose:** Build orchestration for the `int10` shared module and backend selection (`stub`, `x86emu`, `vm86`).
- **Important symbols/config:** `srcs_xorg_int10`, `int10_c_args`, `int10_link`, `_PC`, `_X86EMU`, `_VM86_LINUX`, `NO_SYS_HEADERS`.
- **Dependencies:** Host CPU architecture, Meson option `int10`, external `xorg_x86emu` library for x86emu backend.
- **Integration role:** Determines which implementation files are compiled, so it defines runtime capability profile.
- **Risks:** Wrong backend option yields fully inert behavior (`stub.c`); compile-time macro mix controls major code paths and can hide untested branches.
- **Study notes:** Confirm chosen `int10` option before debugging runtime behavior.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/stub.c`
- **Purpose:** No-op fallback implementation when INT10 backend is unavailable/disabled at build time.
- **Important symbols/config:** Exports all API entry points but returns failure/null (`xf86ExtendedInitInt10`, `xf86Int10ExecSetup`, alloc, exec, mapping).
- **Dependencies:** Only interface headers; no hardware/emulator dependency.
- **Integration role:** Allows module to link while explicitly disabling BIOS execution functionality.
- **Risks:** Callers must handle NULL/false robustly; otherwise silent feature loss (no BIOS POST/VBE services).
- **Study notes:** If INT10 appears “dead,” verify this file was not selected by Meson backend option.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/vbe.c`
- **Purpose:** High-level VBE client over INT10 (`int 0x10, AX=0x4Fxx`) for controller info, mode get/set, EDID/DDC, palette, DPMS, state save/restore, panel ID.
- **Important symbols/config:** `VBEExtendedInit`, `vbeReadEDID`, `VBEGetVBEInfo`, `VBEGetModeInfo`, `VBESaveRestore`, `VBEDPMSSet`, endian helpers (`B_O16/B_O32`), far-pointer conversions (`FARP`, `L_ADD`).
- **Dependencies:** Active `xf86Int10InfoPtr`, real-mode pages from allocator, monitor/DDC helpers (`xf86InterpretEDID`), mode generation (`xf86CVTMode`).
- **Integration role:** Main consumer-facing abstraction used by drivers to access VESA BIOS features without hand-coding interrupts.
- **Risks:** Trusts BIOS-reported pointers/lengths; EDID buffer handling is fixed-size and legacy; many operations assume successful INT10 environment and correct firmware behavior.
- **Study notes:** Start from `VBEExtendedInit` lifecycle (alloc page -> probe -> store context) and then inspect per-function AX/BX/CX contracts.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/vbe.h`
- **Purpose:** Public VBE API/types shared with Xorg drivers.
- **Important symbols/config:** `vbeInfoRec`, packed VBE structs (`VbeInfoBlock`, `VbeModeInfoBlock`, `VbeCRTCInfoBlock`), enums (`ddc_lvl`, `vbeSaveRestoreFunction`, scanline commands), helper macros.
- **Dependencies:** `xf86int10.h`, `xf86DDC.h`, ABI export macros.
- **Integration role:** Defines stable interface between driver code and `vbe.c`/`vbeModes.c`.
- **Risks:** Packed structs and pointer reinterpretation are ABI-sensitive; endian and alignment assumptions matter.
- **Study notes:** Cross-check all struct fields against VBE spec when diagnosing malformed BIOS responses.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/vbeModes.c`
- **Purpose:** Converts VBE mode inventory into Xorg mode pool and metadata, including depth filtering and optional custom CRTC parameter selection.
- **Important symbols/config:** `GetDepthFlag`, `VBEFindSupportedDepths`, `CheckMode`, `VBEGetModePool`, `VBESetModeNames`, `VBESetModeParameters`.
- **Dependencies:** `VBEGetModeInfo`/`VBEGetPixelClock`, Xorg mode validation/monitor APIs.
- **Integration role:** Bridge between BIOS-native mode descriptors and X server `DisplayModeRec` pipeline.
- **Risks:** Relies on BIOS correctness; verbose debug output may be noisy; mode acceptance rules are legacy and may reject/accept edge cases unexpectedly.
- **Study notes:** `VBE_MODE_USABLE` + depth/bpp checks are the critical gate for why modes appear or disappear.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/vbeModes.h`
- **Purpose:** Declarations/macros for VBE mode filtering and mode-pool integration.
- **Important symbols/config:** `VbeModeInfoData`, depth flags (`V_DEPTH_*`), mode-class flags (`V_MODETYPE_*`), usability macros (`VBE_MODE_*`).
- **Dependencies:** `vbe.h` types and Xorg exported symbols.
- **Integration role:** Shared contract for drivers/modules using VBE mode helpers.
- **Risks:** Macro-heavy logic can hide precedence mistakes; callers must pass consistent mode-type flags.
- **Study notes:** Keep this header open while reading `vbeModes.c` to decode filtering behavior quickly.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/x86emu.c`
- **Purpose:** Aggregation translation unit that compiles x86emu core by directly including emulator source fragments.
- **Important symbols/config:** Includes `debug.c`, `decode.c`, `ops*.c`, `prim_ops.c`, `sys.c`.
- **Dependencies:** x86emu source subtree and compile flags set in Meson (`-DNO_SYS_HEADERS` etc.).
- **Integration role:** Supplies CPU emulation engine linked into INT10 x86emu backend.
- **Risks:** Include-based composition can complicate symbol visibility, warnings, and tool-based navigation.
- **Study notes:** Backend behavior bugs often originate in these included emulator files, not INT10 glue code.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/xf86int10.c`
- **Purpose:** Core interrupt dispatcher and BIOS service emulation shims, notably PCI BIOS (`int 0x1A`) and special init vector (`int 0xE6`); plus non-PC fallback video int emulation (`int42_handler`).
- **Important symbols/config:** `Int10Current`, `int_handler`, `int1A_handler`, `intE6_handler`, `findPci`, `pciSlotBX`, optional `SHOW_ALL_DEVICES`.
- **Dependencies:** Register/memory macros, `helper_exec` primitives, libpciaccess config APIs.
- **Integration role:** Central policy point deciding when to emulate internally vs jump into BIOS vector (`run_bios_int`).
- **Risks:** Non-PC video emulation is partial with many not-implemented branches; PCI BIOS emulation may be insufficient for firmware expecting richer behavior.
- **Study notes:** For boot failures, inspect `int_handler` decision path and whether vectors resolve to defaults vs ROM handlers.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/xf86int10.h`
- **Purpose:** Main INT10 public/private header: API, state struct, constants, register/memory helper macros, and private helper declarations.
- **Important symbols/config:** `xf86Int10InfoRec`, `int10MemRec`, memory map constants (`SYS_BIOS`, `V_RAM`, `V_BIOS`), BIOS scratch flags, `MEM_*` and segment macros.
- **Dependencies:** X11 base types, Xorg PCI types, backend register macro headers (`int10Defines.h` indirection).
- **Integration role:** Contract unifying all int10 components and drivers; compile-time `_INT10_PRIVATE` gates internal details.
- **Risks:** Large macro surface increases coupling and hidden side effects; struct field semantics depend on backend and build flags.
- **Study notes:** Treat this as the architecture map; most source files are implementations of symbols declared here.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/xf86int10module.c`
- **Purpose:** Xorg module metadata registration for dynamic loading of `int10`.
- **Important symbols/config:** `VersRec`, `int10ModuleData`, ABI class/version fields.
- **Dependencies:** Xorg module loader ABI.
- **Integration role:** Enables runtime module discovery/loading by the server.
- **Risks:** ABI mismatch would block module load even if code compiles.
- **Study notes:** Usually stable; only relevant when troubleshooting module load/ABI errors.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/xf86x86emu.c`
- **Purpose:** Glue between INT10 framework and x86emu backend: installs interrupt/PIO/memory callbacks and runs emulation loop.
- **Important symbols/config:** `x86emu_do_int`, `xf86ExecX86int10`, `xf86Int10ExecSetup`, callback tables (`X86EMU_pioFuncs`, `X86EMU_memFuncs`, `X86EMU_intrFuncs`).
- **Dependencies:** x86emu API, shared helpers (`setup_int`, `finish_int`, `int_handler`, `x_in*/x_out*`, `Mem_*`).
- **Integration role:** Concrete backend implementation selected by Meson `int10 == 'x86emu'`.
- **Risks:** Global-state coupling through `Int10Current`; emulator memory size hardcoded (`~1MB`) and assumes conventional layout.
- **Study notes:** Debug execution flow here first when interrupts are never reached or emulation halts unexpectedly.

## FILE: `sources/graphics/xserver/hw/xfree86/int10/xf86x86emu.h`
- **Purpose:** Register alias macros mapping generic `X86_*` names onto x86emu environment struct fields.
- **Important symbols/config:** Full 32-bit, 16-bit, and 8-bit register macros (`X86_EAX`, `X86_AX`, `X86_AL`, segment regs, flags).
- **Dependencies:** `x86emu.h` definitions and global emulator state symbol `M` (`_X86EMU_env`).
- **Integration role:** Lets shared INT10 logic compile against a backend-neutral register vocabulary.
- **Risks:** Macro-only indirection can obscure type/side-effect issues during debugging.
- **Study notes:** Essential when tracing register mutations across `setup_int`, handlers, and `finish_int`.

