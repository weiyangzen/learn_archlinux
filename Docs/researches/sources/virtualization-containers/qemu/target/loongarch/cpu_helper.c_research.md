# Research: sources/virtualization-containers/qemu/target/loongarch/cpu_helper.c

Source group: `group-036724-93ebc7581b5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/Kconfig`
- **Purpose:** Declares the `LOONGARCH64` build-time config symbol.
- **Important symbols/config:** `config LOONGARCH64` as `bool` (no prompt/default shown here).
- **Dependencies:** Consumed by QEMU Kconfig/build glue outside this snippet.
- **Integration role:** Feature gate for 64-bit LoongArch target codepaths.
- **Risks:** Minimal here; behavior depends entirely on where this symbol is selected/used.
- **Study notes:** Trace `LOONGARCH64` references in meson/Kconfig to see target enable flow.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/README`
- **Purpose:** High-level target status and quickstart for system and linux-user emulation.
- **Important symbols/config:** Documents supported core (`3A5000`), `--target-list="loongarch64-linux-user"`, CLFS runtime setup.
- **Dependencies:** External Loongson docs/toolchains (`LoongArch-Documentation`, `build-tools` artifacts).
- **Integration role:** Entry doc for validating user-mode emulation and basic command execution.
- **Risks:** Steps rely on external URLs/artifacts that may drift; manual `/lib64` copy is host-invasive.
- **Study notes:** Pair with `docs/system/loongarch/virt.rst` and current CI test targets.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/arch_dump.c`
- **Purpose:** Emits LoongArch ELF core dump notes (`NT_PRSTATUS`, `NT_PRFPREG`).
- **Important symbols/config:** `loongarch_user_regs`, `loongarch_elf_prstatus`, `loongarch_fpu_struct`, `loongarch_cpu_write_elf64_note()`, `cpu_get_dump_info()`, `cpu_get_note_size()`.
- **Dependencies:** `DumpState`, endian conversion helpers (`cpu_to_dump32/64`), `read_fcc()`, ELF constants.
- **Integration role:** Used by system dump path to make guest-debuggable core files matching Linux ABI layouts.
- **Risks:** Hardcoded struct sizes/packing are ABI-sensitive; kernel/uapi layout drift can break compatibility.
- **Study notes:** Verify against current LoongArch Linux `ptrace.h` / `elfcore.h` definitions.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu-csr.h`
- **Purpose:** Canonical CSR numbers and bitfield definitions for LoongArch target code.
- **Important symbols/config:** `LOONGARCH_CSR_*` indices; extensive `FIELD(...)` maps (CRMD, ECFG/ESTAT, TLB/PW*, DMW, debug, perf, etc.).
- **Dependencies:** `hw/core/registerfields.h` macros for generated masks/shifts.
- **Integration role:** Shared contract used by CPU model, MMU, translator, disassembler, GDB, CSR table logic.
- **Risks:** Bitfield aliasing/variant handling (32 vs 64, PTW vs non-PTW semantics) is easy to misuse.
- **Study notes:** Keep this file aligned with spec revisions before touching CSR behavior elsewhere.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu-mmu.h`
- **Purpose:** MMU/TLB interface types and inline PTE semantics helpers.
- **Important symbols/config:** `TLBRet`, `MMUContext`, `cpu_has_ptw()`, `pte_present()`, `pte_write()`, `pte_mkaccess()/pte_mkdirty()`, MMU function declarations.
- **Dependencies:** `CPULoongArchState`, CSR/PTE `FIELD_EX64/DP64` macros, generic QEMU MMU types.
- **Integration role:** Interface between CPU execution paths and MMU implementation in `cpu_helper.c`.
- **Risks:** PTE meaning flips with PTW (`V/D` vs `P/W`), so mixed-mode assumptions can cause protection bugs.
- **Study notes:** Read with `cpu_helper.c` to understand when A/D bits are software vs hardware-managed.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu-param.h`
- **Purpose:** Target-wide address/page constants.
- **Important symbols/config:** `TARGET_VIRT_ADDR_SPACE_BITS 48`, `TARGET_PAGE_BITS 12`.
- **Dependencies:** Generic target memory/translation code.
- **Integration role:** Governs virtual-address validity checks and page granularity assumptions.
- **Risks:** If LA32/VA32 behavior diverges, global constants must stay consistent with runtime mode checks.
- **Study notes:** Confirm where `TARGET_VIRT_ADDR_SPACE_BITS` is used in LA32 execution paths.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu-qom.h`
- **Purpose:** QOM type identifiers and declaration macros for LoongArch CPUs.
- **Important symbols/config:** `TYPE_LOONGARCH_CPU`, `TYPE_LOONGARCH32_CPU`, `TYPE_LOONGARCH64_CPU`, `OBJECT_DECLARE_CPU_TYPE(...)`.
- **Dependencies:** `hw/core/cpu.h` and QOM type system.
- **Integration role:** Enables object creation/class lookup and model naming conventions (`model-loongarch-cpu`).
- **Risks:** Type-name drift breaks `-cpu` resolution and class registration.
- **Study notes:** Cross-check with `loongarch_cpu_type_infos` in `cpu.c`.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu.c`
- **Purpose:** Main LoongArch CPU implementation: model init, reset, IRQ/work logic, properties, class wiring.
- **Important symbols/config:** model init fns (`la464`, `la132`, `max`, `host`), feature setters (`lsx`, `lasx`, `msgint`, `ptw`), reset (`loongarch_cpu_reset_hold`), type table (`DEFINE_TYPES`).
- **Dependencies:** KVM/TCG conditionals, CSR helpers, GDB registration, timer/interrupt infra, VMState sysemu ops.
- **Integration role:** Central glue between architectural state (`cpu.h`) and accelerator/runtime subsystems.
- **Risks:** Global `static bool initialized` in CSR-flag setup is process-wide; mixed-model assumptions may leak. Feature interdependency logic (LSX/LASX toggling) is delicate.
- **Study notes:** Track init order: instance init -> realize -> reset -> per-accel feature finalization.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu.h`
- **Purpose:** Core architecture state/types/constants for LoongArch target.
- **Important symbols/config:** `CPULoongArchState`, `LoongArchCPU`, CSR/cpucfg bitfields, exception codes, vector register unions (`VReg`, `fpr_t`), MMU indices, helpers `is_la64()/is_va32()/set_pc()`.
- **Dependencies:** QEMU CPU core headers, registerfields, timer/memory headers, CSR index definitions.
- **Integration role:** Single source of truth for CPU state layout used by emulation, debug, migration, dumps.
- **Risks:** Struct layout changes are high impact (migration/GDB/core-dump/translator coupling); many conditional fields under `CONFIG_TCG`/`CONFIG_USER_ONLY`.
- **Study notes:** Treat as ABI-like internal contract; audit all consumers before any field reorder/removal.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/cpu_helper.c`
- **Purpose:** MMU translation helpers: PTW walk, PTE checks, DMW mapping, debug phys-addr lookup.
- **Important symbols/config:** `loongarch_check_pte()`, `loongarch_ptw()`, `get_physical_address()`, `loongarch_palen_mask()`, `get_dir_base_width()`.
- **Dependencies:** address-space load/store APIs, CSR fields, TCG TLB lookup path, atomic cmpxchg on RAM.
- **Integration role:** Runtime address translation backend for execution and debugger memory access.
- **Risks:** PTW walk/update complexity (huge-page buddy handling + atomic A/D updates) is concurrency-sensitive; invalid `dir_width` assumptions can cause bad indexing.
- **Study notes:** Validate edge cases: huge pages, PTW on/off transitions, debug-path behavior when TLB miss but mapping exists.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/csr.c`
- **Purpose:** CSR metadata table mapping CSR numbers to state offsets/flags and access hooks.
- **Important symbols/config:** `CSRInfo csr_info[]`, macros `CSR_OFF_*`, APIs `get_csr()` and `set_csr_flag()`.
- **Dependencies:** `CPULoongArchState` field layout (`offsetof`), CSR index macros.
- **Integration role:** Shared lookup for CSR dump/access policy (readonly/io/unused/exitTB).
- **Risks:** Table is static-global; runtime flag mutation is global, not per-CPU. `offset==0` treated as invalid sentinel.
- **Study notes:** If per-model CSR availability diverges, check whether global flag mutation is sufficient.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/csr.h`
- **Purpose:** CSR metadata types/flags public interface.
- **Important symbols/config:** `CSRFL_READONLY`, `CSRFL_EXITTB`, `CSRFL_IO`, `CSRFL_UNUSED`; `CSRInfo`; `get_csr()`/`set_csr_flag()`.
- **Dependencies:** `cpu-csr.h` numbering.
- **Integration role:** Contract between CSR table and users (`cpu.c`, translators, dumps).
- **Risks:** `GenCSRFunc` is untyped (`void (*)(void)`) placeholder-style; strong typing may be needed if function callbacks expand.
- **Study notes:** Map where `readfn/writefn` are actually consumed to assess future extension safety.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/disas.c`
- **Purpose:** LoongArch disassembler printer (scalar + LSX + LASX) built around decode tables.
- **Important symbols/config:** `print_insn_loongarch()`, `DisasContext`, `output(...)` macro, CSR name map, many `trans_*` formatting handlers, `decode-insns.c.inc`.
- **Dependencies:** binutils disassembler interface (`disassemble_info`), generated decode include, CSR indices.
- **Integration role:** Human-readable instruction output for debugging, tracing, and tooling.
- **Risks:** Very large hand-maintained/expanded instruction mapping is drift-prone vs ISA updates; missing CSR names resolve to `"Undefined CSR"`.
- **Study notes:** Confirm how `decode-insns.c.inc` is generated and regenerate policy when ISA additions land.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/gdbstub.c`
- **Purpose:** GDB register access for LoongArch core/FPU/LSX/LASX state.
- **Important symbols/config:** `loongarch_cpu_gdb_read_register()`, `loongarch_cpu_gdb_write_register()`, `read_fcc()/write_fcc()`, coprocessor registration by `cpucfg[2]` feature bits.
- **Dependencies:** QEMU gdbstub helpers, CPU state layout, vector widths (`LSX_LEN`, `LASX_LEN`).
- **Integration role:** Enables remote debugging fidelity for scalar and vector architectural state.
- **Risks:** Register write policy is permissive (e.g., GPR0 writes accepted in code path); feature-driven XML registration must match actual enabled state.
- **Study notes:** Validate against `loongarch-*.xml` register ordering and widths to avoid debugger mismatch.

### FILE: `sources/virtualization-containers/qemu/target/loongarch/helper.h`
- **Purpose:** Thin include wrapper to pull in `tcg/helper.h`.
- **Important symbols/config:** No local symbols; just inclusion boundary.
- **Dependencies:** TCG helper infrastructure.
- **Integration role:** Conventional target-local include anchor for helper declarations/macros in related source.
- **Risks:** None intrinsic; value is mostly organizational.
- **Study notes:** Check sibling source files for helper prototype usage to confirm intended layering.

