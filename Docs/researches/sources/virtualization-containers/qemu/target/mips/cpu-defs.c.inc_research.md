# Research: sources/virtualization-containers/qemu/target/mips/cpu-defs.c.inc

Source group: `group-036734-9236daf61b5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/mips/Kconfig`
- **Purpose:** Declares top-level build knobs for MIPS targets in QEMU.
- **Important symbols/configuration:** `config MIPS` (bool), `config MIPS64` (bool, `select MIPS`), and `imply SEMIHOSTING if TCG` on `MIPS`.
- **Dependencies:** Kconfig core; semihosting path is conditionally tied to TCG builds.
- **Integration role:** Gates compilation/feature visibility for the whole `target/mips` subtree.
- **Risks:** `imply` is weaker than `select`; semihosting can still end up off depending on global config resolution.
- **Study notes:** Distinguish `MIPS64 -> select MIPS` (hard relation) from `MIPS -> imply SEMIHOSTING` (soft relation).

## `sources/virtualization-containers/qemu/target/mips/cpu-defs.c.inc`
- **Purpose:** Central CPU model table (`mips_defs[]`) plus init helpers (`fpu_init`, `mvp_init`) for MIPS emulation.
- **Important symbols/configuration:** Baseline macros `MIPS_CONFIG0..5`; per-model fields like `CP0_Config*`, `CP1_fcr*`, `insn_flags`, `SEGBITS/PABITS`, `mmu_type`, `CCRes`, R/W bitmasks; `mips_defs_number`.
- **Dependencies:** Bitfield macros/types from `cpu.h` and `internal.h`; feature flags from `mips-defs.h`; runtime helpers like `ase_mt_available`, `env_archcpu`, `g_malloc0`.
- **Integration role:** Included by `cpu.c`; drives reset-time architectural state and CPU type registration behavior.
- **Risks:** Large hand-maintained matrix is drift-prone (bitmask/feature inconsistency). There is explicit TODO in `mvp_init` indicating partial MIPS-MT/VPE modeling.
- **Study notes:** Treat each entry as “architectural contract” for that virtual CPU; compare `insn_flags` and CP0 config bits together, not independently.

## `sources/virtualization-containers/qemu/target/mips/cpu-param.h`
- **Purpose:** Defines target virtual address-space width and page size constants.
- **Important symbols/configuration:** `TARGET_VIRT_ADDR_SPACE_BITS` is `48` for `TARGET_ABI_MIPSN64`, otherwise `31` in `CONFIG_USER_ONLY`, else `32`; `TARGET_PAGE_BITS=12`.
- **Dependencies:** Compile-time defines `TARGET_ABI_MIPSN64`, `CONFIG_USER_ONLY`.
- **Integration role:** Shared sizing constants used by target memory/MMU interfaces.
- **Risks:** User-mode 31-bit VA vs system-mode 32-bit VA can cause subtle assumptions bugs if code expects one uniform width.
- **Study notes:** This file is pure policy constants; behavior differences are ABI/build-profile driven, not runtime.

## `sources/virtualization-containers/qemu/target/mips/cpu-qom.h`
- **Purpose:** QOM type declarations for MIPS CPU classes.
- **Important symbols/configuration:** `TYPE_MIPS_CPU` (`"mips-cpu"` or `"mips64-cpu"`), `OBJECT_DECLARE_CPU_TYPE(...)`, `MIPS_CPU_TYPE_SUFFIX`, `MIPS_CPU_TYPE_NAME(model)`.
- **Dependencies:** QOM/CPU framework (`hw/core/cpu.h`), `TARGET_MIPS64`.
- **Integration role:** Naming/type glue used by class registration and dynamic lookup in `cpu.c`.
- **Risks:** CPU type string mismatches break object_class lookup and CPU instantiation.
- **Study notes:** Model concrete type names are generated as `"<model>-mips[-64]-cpu"` via suffix macro path.

## `sources/virtualization-containers/qemu/target/mips/cpu.c`
- **Purpose:** Main MIPS CPU implementation: state dump, reset, realize/unrealize, class registration, CPU type registration, TCG hooks.
- **Important symbols/configuration:** `mips_cpu_reset_hold`, `mips_cpu_realizefn`, `mips_cpu_has_work`, `mips_tcg_ops`, `mips_sysemu_ops`, `CPU_FREQ_HZ_DEFAULT=200MHz`, include of `cpu-defs.c.inc`.
- **Dependencies:** QEMU core device/CPU frameworks, clocks, resettable framework, semihosting (system mode), TCG interfaces, MMU/FPU/MSA helpers.
- **Integration role:** Orchestrates CPU lifecycle and binds per-model definitions to runtime `CPUMIPSState`; registers all MIPS CPU types at init.
- **Risks:** Reset path is highly stateful and split by `CONFIG_USER_ONLY`/`TARGET_MIPS64`; regressions here can silently affect interrupts/MMU/FPU/hflags. Clock fallback warns and forces default frequency if unconnected.
- **Study notes:** Read reset logic first to understand final architectural state; then map how `compute_hflags`, `restore_pamask`, `msa_reset`, `fp_reset` finalize execution semantics.

## `sources/virtualization-containers/qemu/target/mips/cpu.h`
- **Purpose:** Primary target header: CPU state structs, CP0/CP1 bit definitions, hflags model, inline helpers, public APIs.
- **Important symbols/configuration:** `CPUMIPSState`, `TCState`, `CPUMIPSFPUContext`, `CPUMIPSMVPContext`, huge CP0 bitfield macro set, exception enum, hflags/TB masks, ASE/ISA capability checks.
- **Dependencies:** QEMU exec core headers, clock/memory interfaces, `mips-defs.h`, softfloat types.
- **Integration role:** Shared contract across translation, helpers, gdbstub, MMU, reset, and runtime execution.
- **Risks:** Macro-heavy layout is fragile; bit position mistakes can globally corrupt behavior. Note explicit comment: FPU/MSA mapping not tested on big-endian hosts.
- **Study notes:** Use as authoritative reference for CP0 field names/bit positions and `hflags` semantics when tracing runtime behavior.

## `sources/virtualization-containers/qemu/target/mips/fpu.c`
- **Purpose:** Defines static FPU metadata tables.
- **Important symbols/configuration:** `ieee_rm[4]` mapping FCR31 RM bits to softfloat modes; `fregnames[32]`.
- **Dependencies:** Softfloat helper types (`FloatRoundMode`), `fpu_helper.h`.
- **Integration role:** Used by FPU state restoration and debug dumps/gdb interactions.
- **Risks:** Incorrect RM table ordering would globally mis-handle floating-point rounding semantics.
- **Study notes:** Small file but high semantic impact via `ieee_rm` consumed in inline restore helpers.

## `sources/virtualization-containers/qemu/target/mips/fpu_helper.h`
- **Purpose:** FPU/MSA floating-point status management helpers and declarations for float classification helpers.
- **Important symbols/configuration:** `restore_rounding_mode`, `restore_flush_mode`, `restore_snan_bit_mode`, `restore_fp_status`, `fp_reset`, `restore_msa_fp_status`.
- **Dependencies:** Softfloat control APIs, `cpu.h` bit definitions (`FCR31_*`, `MSACSR_*`).
- **Integration role:** Called during reset and control-register writes to align softfloat runtime with MIPS architectural mode bits.
- **Risks:** NaN/FTZ/rule selection is architecture-version sensitive; wrong selection changes guest-visible IEEE behavior and exception flags.
- **Study notes:** Critical for IEEE754-1985 vs 2008 compatibility model (`NAN2008`, default NaN behavior, 3-NaN propagation rules).

## `sources/virtualization-containers/qemu/target/mips/gdbstub.c`
- **Purpose:** Implements MIPS register read/write mapping for GDB remote protocol.
- **Important symbols/configuration:** `mips_cpu_gdb_read_register`, `mips_cpu_gdb_write_register`; FPU window `n=38..71`; PC low bit toggles `MIPS_HFLAG_M16`.
- **Dependencies:** `cpu.h`, `internal.h`, gdbstub helper API, `restore_fp_status`.
- **Integration role:** Debugger-facing state serialization/deserialization for core/FPU/CP0-selected registers.
- **Risks:** Register index mapping errors break debugger correctness; writes to status/cause are gated in user-mode (`CONFIG_USER_ONLY`), so behavior differs by build.
- **Study notes:** FR mode handling changes FPR element size view; FIR (`fcr0`) is read-only by design in write path.

## `sources/virtualization-containers/qemu/target/mips/helper.h`
- **Purpose:** TCG helper declaration catalog for MIPS instruction emulation.
- **Important symbols/configuration:** `DEF_HELPER_*` declarations spanning exceptions, memory ops, CP1/FPU ops, DSP, MSA, Loongson/vendor extensions; conditional blocks for `TARGET_MIPS64` and `CONFIG_USER_ONLY`.
- **Dependencies:** QEMU TCG helper macro system; included generated helper include fragments (`tcg/*.inc`).
- **Integration role:** Declares callable helper ABI between translated code and C helper implementations.
- **Risks:** Signature drift between declarations and implementations can cause runtime misbehavior that is hard to diagnose.
- **Study notes:** This is interface surface, not implementation; useful for capability discovery and feature coverage mapping.

## `sources/virtualization-containers/qemu/target/mips/internal.h`
- **Purpose:** Internal target definitions for MMU types, CPU model struct, MMU/TLB interfaces, interrupt logic, and core inline state helpers.
- **Important symbols/configuration:** `enum mips_mmu_types`, `struct mips_def_t`, `CPUMIPSTLBContext`, `r4k_tlb_t`, `cpu_mips_hw_interrupts_enabled/pending`, `compute_hflags`, `restore_pamask`.
- **Dependencies:** `cpu.h`, memattrs, optional TCG internals.
- **Integration role:** Bridges static CPU definitions to runtime execution semantics (MMU, interrupt gating, mode/hflag derivation).
- **Risks:** `compute_hflags` is a central semantic reducer from CP0/ISA bits to execution mode; mistakes cascade into translation/MMU/privilege behavior.
- **Study notes:** When debugging privilege or feature enablement bugs, inspect `compute_hflags` and interrupt pending/enabled logic first.

## `sources/virtualization-containers/qemu/target/mips/meson.build`
- **Purpose:** Build wiring for MIPS target sources.
- **Important symbols/configuration:** Adds `cpu.c`, `fpu.c`, `gdbstub.c`, `msa.c` into `mips_ss`; includes `zlib`; conditionally enters `system/`; always enters `tcg/`; maps source sets to `target_arch/target_system_arch/target_user_arch`.
- **Dependencies:** Meson source-set machinery and higher-level `have_system`.
- **Integration role:** Determines compilation units and feature partitioning across user/system builds.
- **Risks:** Missing source listing or wrong conditional split leads to link/feature gaps by target mode.
- **Study notes:** `mips_user_ss` and `mips_system_ss` are extension points populated in subdirs.

## `sources/virtualization-containers/qemu/target/mips/mips-defs.h`
- **Purpose:** Defines ISA/ASE/vendor feature bitmasks and composed CPU generation macros.
- **Important symbols/configuration:** `ISA_MIPS*`, `ASE_*`, vendor `INSN_*`, composite `CPU_MIPS32R*` / `CPU_MIPS64R*`, `MIPS_TLB_MAX`.
- **Dependencies:** Used broadly by CPU model definitions and runtime feature checks.
- **Integration role:** Canonical feature vocabulary for `insn_flags` throughout target/mips.
- **Risks:** Bit allocation collisions or wrong composition macros would mis-advertise CPU capabilities.
- **Study notes:** Interpret model `insn_flags` by decomposing through this file; vendor extension bits are separate from base ISA bits.

## `sources/virtualization-containers/qemu/target/mips/msa.c`
- **Purpose:** Resets and initializes MSA execution state and floating-point behavior.
- **Important symbols/configuration:** `msa_reset`; enables `CP0C5_MSAEn` and CU1/FR in user-mode; initializes `msacsr`; configures softfloat tininess/NaN/FTZ rules for MSA.
- **Dependencies:** `ase_msa_available`, CP0/Status bits from `cpu.h`, softfloat APIs, `restore_msa_fp_status`.
- **Integration role:** Called from CPU reset path to make MSA architectural state coherent with CPU capabilities.
- **Risks:** MSA FP behavior is nuanced (tininess timing vs FTZ behavior); misconfiguration causes guest-visible numerical/exception differences.
- **Study notes:** MSA uses its own `msa_fp_status`; do not assume CP1 scalar FP status rules are identical.

