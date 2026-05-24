# Research: sources/virtualization-containers/qemu/target/i386/tcg/cc_helper_template.h.inc

Source group: `group-036717-77fbae6a6530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/i386/tcg/access.c`
- **Purpose:** Fast-path guest memory block access for x86 TCG, with fallback to MMU helpers when direct host pointers are unavailable or unsafe.
- **Important symbols/config:**
  - `access_prepare_mmu`, `access_prepare`: initialize `X86Access` and probe host mappings (`probe_access`).
  - `access_ptr`: resolves sub-access pointer within 1–2-page prepared window; returns `NULL` to force slow helper path.
  - `access_ld{b,w,l,q}` / `access_st{b,w,l,q}`: typed little-endian loads/stores with fast pointer path + `cpu_ld/st*_mmuidx_ra` fallback.
  - `CONFIG_USER_ONLY` alters cross-page behavior and assumptions.
- **Dependencies:** `cpu.h`, TCG load/store helpers (`accel/tcg/cpu-ldst.h`), probe interface (`accel/tcg/probe.h`), page constants (`exec/target_page.h`), `X86Access` from `access.h`.
- **Integration role:** Utility layer used by instruction/helper code that needs repeated memory accesses within a bounded region while preserving correct MMU exception semantics.
- **Risks:**
  - Subtle cross-page and alignment logic in `access_ptr`; wrong assumptions can cause incorrect direct-pointer use.
  - Reliance on `assert` for bounds/properties; behavior differs in debug vs release.
  - `haddr1 == NULL` intentionally forces slow path; callers must tolerate that as non-error.
- **Study notes:** Trace lifecycle: `access_prepare*` -> `access_ptr` -> typed access helper fallback. Pay attention to page split (`size1/size2`) and contiguous-host-page optimization.

## `sources/virtualization-containers/qemu/target/i386/tcg/access.h`
- **Purpose:** Defines the `X86Access` descriptor and typed block access API.
- **Important symbols/config:**
  - `X86Access` fields: `vaddr`, `haddr1/2`, `size/size1`, plus fallback context (`mmu_idx`, `env`, `ra`).
  - Public API: prepare (`access_prepare*`) and scalar load/store wrappers.
- **Dependencies:** `CPUX86State`, `MMUAccessType`, target address typedefs from surrounding x86/QEMU headers.
- **Integration role:** Shared contract between decoder/emitter/helper code and memory access implementation.
- **Risks:** API assumes “at most 2 pages” usage pattern; misuse with larger regions would violate design assumptions.
- **Study notes:** Read together with `access.c`; header comment about XSAVE-sized accesses explains expected usage scale.

## `sources/virtualization-containers/qemu/target/i386/tcg/bpt_helper.c`
- **Purpose:** Breakpoint/single-step helper entry points.
- **Important symbols/config:**
  - `helper_single_step`: checks HW breakpoints (system mode), sets `DR6_BS`, raises `#DB` (`EXCP01_DB`).
  - `helper_rechecking_single_step`: triggers single-step only if `TF` remains set.
  - `CONFIG_USER_ONLY` excludes HW-breakpoint checks/DR6 update.
- **Dependencies:** exception helpers (`raise_exception`), x86 state bits (`TF_MASK`, `DR6_BS`), `check_hw_breakpoints`.
- **Integration role:** Called from translated execution flow to implement architectural debug behavior.
- **Risks:** Debug-exception ordering/side effects are architecture-sensitive; changes can break guest debuggers or kernel trap logic.
- **Study notes:** Compare with other debug-path helpers to understand exact exception timing guarantees.

## `sources/virtualization-containers/qemu/target/i386/tcg/cc_helper.c`
- **Purpose:** Computes x86 condition flags (full or partial) from deferred-flag operands/ops in TCG.
- **Important symbols/config:**
  - Template instantiation via `cc_helper_template.h.inc` for 8/16/32/(64) widths.
  - `helper_cc_compute_all`, `helper_cc_compute_c`, `helper_cc_compute_nz`: central flag computation dispatch by `CC_OP_*`.
  - `helper_read_eflags` / `helper_write_eflags`: bridge between lazy flags and architectural `EFLAGS`.
  - `helper_clts`: clears TS in CR0/hflags.
- **Dependencies:** `cpu.h` flag macros (`CC_*`, `CC_OP_*`), generated per-width compute functions, helper ABI headers.
- **Integration role:** Core correctness layer for arithmetic/logic/control-flow instructions relying on lazy flag model.
- **Risks:**
  - Large `switch` matrix: missing/incorrect op mapping yields silent semantic drift.
  - Width/sign/parity handling is easy to regress, especially with 64-bit conditional paths.
  - ADX/ADOX dual-carry semantics are nontrivial (`compute_all_adcx/adox/adcox`).
- **Study notes:** Start from `CC_OP` producers in emit/translate, then verify how `cpu_cc_compute_all` materializes flags at consumption points.

## `sources/virtualization-containers/qemu/target/i386/tcg/cc_helper_template.h.inc`
- **Purpose:** Macro template generating width-specific AF/CF/OF (+ carry-only helpers) logic for arithmetic/shift/bitmanip ops.
- **Important symbols/config:**
  - Width selection via `SHIFT` -> `DATA_BITS`, `DATA_TYPE`, optional `WIDER_TYPE`.
  - Generated families: `compute_aco_*` and `compute_c_*` for add/adc/sub/sbb/inc/dec/shifts/BMI-like ops.
  - `compute_aco_cout*` derives AF/CF/OF from carry-out vectors.
- **Dependencies:** Macros/functions from surrounding compile unit (`glue`, `lshift`, `ADD_COUT_VEC`, `SUB_COUT_VEC`, `CC_*`).
- **Integration role:** Mechanical source of consistent per-width flag formulas used by `cc_helper.c`.
- **Risks:** Template macro context is fragile; missing macro definitions or type-width mismatches can introduce subtle arithmetic bugs.
- **Study notes:** Validate one op across widths (e.g., `adc`) to confirm understanding of `WIDER_TYPE` fast path vs fallback logic.

## `sources/virtualization-containers/qemu/target/i386/tcg/decode-new.c.inc`
- **Purpose:** New table-driven x86 decoder for TCG translation, covering prefix parsing, opcode table dispatch, operand decode, legality checks, VEX/CPUID gating, and dispatch to `gen_*` emitters.
- **Important symbols/config:**
  - Macro DSL (`X86_OP_ENTRY*`, `X86_OP_GROUP*`, `cpuid`, `chk`, `vex*`, `p_*`) defines opcode metadata compactly.
  - Core flow: `disas_insn` -> prefix/VEX parse -> `decode_insn` -> `has_cpuid_feature`/`validate_vex`/checks -> operand loads -> `decode.e.gen` -> writeback/flags.
  - Large tables: `opcodes_root`, `opcodes_0F`, `opcodes_0F38_*`, `opcodes_0F3A`.
  - Addressing decode: `decode_modrm` handles 16/32/64-bit modes, SIB, RIP-relative, VSIB constraints.
  - Instruction-length and cross-page fault ordering in `advance_pc`.
- **Dependencies:** `DisasContext`, `CPUX86State`, TCG helpers (`gen_*`, `gen_load`, `gen_writeback`, exception generators), CPUID/flag macros, translator memory fetch APIs.
- **Integration role:** Front door of x86 translation pipeline; converts byte stream into semantically checked decoded instruction plus emitter invocation.
- **Risks:**
  - Extremely high complexity and dense metadata; small table/check mistakes can change ISA legality or exception precedence.
  - Prefix/VEX interactions (`REP/F2/F3/66`, `vex_v/l/w`, class checks) are easy regression points.
  - Correct exception ordering (#UD vs #GP vs page fault vs VMEXIT) is encoded in control flow and must match hardware expectations.
  - Mixed legacy/MMX/SSE/AVX compatibility logic (`X86_SPECIAL_MMX`, alignment classes, AVX enable flags) is subtle.
- **Study notes:** Best learning path is execution order, not table breadth:
  1. `disas_insn` state init + prefix/VEX parsing.
  2. `decode_insn` operand-size and operand-form decode.
  3. legality gates (`cpuid`, `check`, lock acceptance, `validate_vex`).
  4. load/gen/writeback/CC update.
  Then sample a few opcode families (ALU group, MOV variants, VEX vector op) end-to-end.

## `sources/virtualization-containers/qemu/target/i386/tcg/decode-new.h`
- **Purpose:** Type system and metadata schema for the new decoder.
- **Important symbols/config:**
  - Enums defining operand kinds/sizes/features/checks/special handling: `X86OpType`, `X86OpSize`, `X86CPUIDFeature`, `X86InsnCheck`, `X86InsnSpecial`, `X86VEXSpecial`, `X86OpUnit`.
  - `X86OpEntry`: compact per-opcode descriptor used by decode tables.
  - `X86DecodedOp`, `AddressParts`, `X86DecodedInsn`: runtime decoded instruction representation passed to emitters.
- **Dependencies:** QEMU target types (`MemOp`, `target_ulong`, TCG values), `DisasContext`, `CPUX86State`.
- **Integration role:** Shared contract between decode tables (`decode-new.c.inc`) and codegen helpers (`gen_*` users).
- **Risks:** Bitfield layout and enum/value coupling are central; incompatible edits can silently corrupt decode behavior.
- **Study notes:** Keep this header open while reading table entries in `decode-new.c.inc`; it is the key to interpreting macro arguments and decode semantics.

