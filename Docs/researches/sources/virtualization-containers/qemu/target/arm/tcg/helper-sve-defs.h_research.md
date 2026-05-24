# Research: sources/virtualization-containers/qemu/target/arm/tcg/helper-sve-defs.h

Source group: `group-036687-3b2f784f6180`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/arm/tcg/helper-sve-defs.h`

- **Purpose**: Central declaration table for ARM TCG helper entry points covering SVE, SVE2, SVE2.1, SME-adjacent ops, predicate ops, reductions, FP/vector math, and SVE memory ops (including MTE and endian variants).
- **Important symbols/config**:
  - `DEF_HELPER_FLAGS_{2..7}` macros define helper signature + TCG call properties.
  - Call flags like `TCG_CALL_NO_RWG`, `TCG_CALL_NO_WG`, `TCG_CALL_NO_RWG_SE` encode side-effect/optimization constraints for TCG.
  - Naming encodes operation + operand shape (`zpzz`, `ppzz`, `zzw`, etc.) + element width suffix (`_b/_h/_s/_d/_q`).
  - Types (`ptr`, `env`, `tl`, `fpst`, `i32/i64/s32/s64`) define ABI for translator/helper boundary.
- **Dependencies**: TCG helper macro system, ARM translator decode paths that emit helper calls, and corresponding helper implementations in ARM TCG source.
- **Integration role**: Acts as ABI contract between generated TCG IR and C helpers; if a helper is emitted by translation, it must be declared here with exact signature/flags.
- **Risks**:
  - Declaration/implementation drift (wrong arg count/type or flags) can cause subtle runtime corruption.
  - Massive combinatorial lists (width/endian/MTE/feature variants) are error-prone for omissions or copy/paste mistakes.
  - Feature-gating mismatches (declared but unreachable or vice versa) complicate maintenance.
- **Study notes**:
  - Learn naming grammar first; then map families (ALU/predicate/FP/load-store) rather than reading linearly.
  - Track memory helpers by axes: `ld/st`, `ff/nf`, sign/zero extension, endian, MTE, vector width.

---

## `sources/virtualization-containers/qemu/target/arm/tcg/hflags.c`

- **Purpose**: Rebuilds ARM TCG translation-block flags (`hflags`) from live CPU state so TB generation/caching reflects architectural mode, privilege, traps, memory semantics, and feature enablement.
- **Important symbols/config**:
  - Core rebuild flow: `rebuild_hflags_internal()` -> `rebuild_hflags_a64()` / `rebuild_hflags_a32()` / `rebuild_hflags_m32()`.
  - Shared helpers: `aprofile_require_alignment()`, `sme_fa64()`, `zt0_exception_el()`, `fgt_svc()`, `mve_no_pred()`.
  - Exported rebuild helpers for runtime EL changes: `HELPER(rebuild_hflags_*)`.
  - TB state export: `arm_get_tb_cpu_state()`.
  - Debug consistency check: `assert_hflags_rebuild_correctly()` under `CONFIG_DEBUG_TCG`.
  - Build-time config impact: `CONFIG_USER_ONLY` bypasses system alignment enforcement logic.
- **Dependencies**:
  - ARM CPU state (`CPUARMState`), cpregs, feature probes (`cpu_isar_feature`, `arm_feature`), MMU index helpers, SCTLR/HCR/TCR/PSTATE/FPCR bits.
  - TCG TB interfaces (`translation-block.h`, `accel/tcg/cpu-ops.h`).
- **Integration role**:
  - Produces TB key material (`pc`, `flags`, `flags2`) used for TB lookup/reuse.
  - Encodes complex runtime state (SVE/SME/MTE/FGT/NV/BTI/GCS/endianness/alignment) into compact translator-visible flags.
- **Risks**:
  - Any missed state bit can cause wrong TB reuse (functional bugs that are hard to reproduce).
  - Subtle duplicated logic (notably MTE `ATA`/`MTE_ACTIVE` vs `ATA0`/`MTE0_ACTIVE`) is easy to regress.
  - Feature interaction precedence (FP vs SVE vs SME traps, FGT + NV trap bits) is correctness-critical.
- **Study notes**:
  - Follow per-architecture rebuild functions separately first; then compare shared flag paths.
  - Comments are high-value: many encode architectural precedence rules and why redundant flags are duplicated for translator simplicity.

---

## `sources/virtualization-containers/qemu/target/arm/tcg/idau.c`

- **Purpose**: Registers the QOM interface type for v8-M IDAU integration.
- **Important symbols/config**:
  - `idau_types[]` defines `TYPE_IDAU_INTERFACE` with `TYPE_INTERFACE` parent and class size `IDAUInterfaceClass`.
  - `DEFINE_TYPES(idau_types)` performs type registration.
- **Dependencies**: QOM type system and `target/arm/tcg/idau.h`.
- **Integration role**: Enables boards/SoCs to implement and expose an IDAU object consumable by ARM CPU models.
- **Risks**: Minimal code here; main risk is downstream implementations not providing expected interface behavior.
- **Study notes**: Pair this with `idau.h` and board/SoC implementations to see actual security attribution policy.

---

## `sources/virtualization-containers/qemu/target/arm/tcg/idau.h`

- **Purpose**: Declares the v8-M IDAU QOM interface contract used for security attribution decisions during MPU/SAU checks.
- **Important symbols/config**:
  - Type macros/checkers: `TYPE_IDAU_INTERFACE`, `IDAU_INTERFACE(...)`, `DECLARE_CLASS_CHECKERS(...)`.
  - Sentinel: `IREGION_NOTVALID`.
  - Interface method: `IDAUInterfaceClass::check(...)` returning attribution via out-params (`iregion`, `exempt`, `ns`, `nsc`).
- **Dependencies**: `qom/object.h`; consumers in ARM CPU/security attribution paths.
- **Integration role**: Defines how platform logic injects address security attributes into generic CPU execution model.
- **Risks**:
  - Out-parameter contract is easy to misuse (partial initialization bugs).
  - `uint32_t address` suggests 32-bit address path; users must ensure this matches intended v8-M address model.
- **Study notes**: Validate all implementers set every out-param on every path and document platform-specific `iregion` numbering.

---

## `sources/virtualization-containers/qemu/target/arm/tcg/m-nocp.decode`

- **Purpose**: Early decodetree rules for M-profile coprocessor-space instructions to enforce NOCP UsageFault precedence over UNDEF, with architecturally defined exceptions.
- **Important symbols/config**:
  - Processed by `scripts/decodetree.py`.
  - Field/arg defs: `%vd_dp`, `%vd_sp`, `%vldr_sysreg`, `%imm7_0x4`, `&nocp`, `&vldr_sysreg`.
  - Explicit exceptions before generic NOCP blocks: `VLLDM_VLSTM`, `VSCCLRM`, and FP system-register access patterns (`VMSR_VMRS`, `VLDR_sysreg`, `VSTR_sysreg`).
  - Catch-all ranges: `NOCP` and `NOCP_8_1` (cp=10 range from v8.1M).
- **Dependencies**: Decodetree generation pipeline and the main ARM M-profile decode/translator path this file precedes.
- **Integration role**: Acts as a front guard decode stage so fault ordering matches ARM rules before normal instruction decode.
- **Risks**:
  - Pattern ordering errors can silently break exception-priority semantics.
  - ISA evolution (new coprocessor-space encodings) may require updates to exception list and NOCP ranges.
- **Study notes**:
  - Read alongside ARM rule references in comments (`IsCPInstruction`, `R_QLGM`) and generated decode output to verify precedence behavior.

