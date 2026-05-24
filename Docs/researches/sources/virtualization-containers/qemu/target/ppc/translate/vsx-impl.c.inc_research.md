# Research: sources/virtualization-containers/qemu/target/ppc/translate/vsx-impl.c.inc

Source group: `group-036750-fa63eef8c69f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/ppc/translate/vmx-impl.c.inc`
- **Purpose**: Implements PPC Altivec/VMX instruction translation into TCG IR (`trans_*`, `gen_*`, `do_*`), including loads/stores, integer/logical/vector ops, compares, shifts/rotates, BCD, crypto, and ISA 3.0/3.1 additions.
- **Important symbols/config**:
  - Register access helpers: `gen_avr_ptr`, `get_avr64`, `set_avr64`, `get_avr_full`, `set_avr_full`.
  - Feature gates: `REQUIRE_INSNS_FLAGS*`, `REQUIRE_VECTOR`, `REQUIRE_VSX`, with exceptions (`POWERPC_EXCP_VPU`, invalid opcode).
  - Dispatch/boilerplate macros: `GEN_VXFORM*`, `GEN_VXRFORM*`, `TRANS*`; dual-form handlers use `Rc`/`Rc21` and feature-flag pairs.
  - TCG vector paths: heavy use of `tcg_gen_gvec_*` with fallback helpers (`gen_helper_*`) for unsupported/complex cases.
- **Dependencies**:
  - PPC decode/translator framework (`DisasContext`, `arg_*`, opcode field helpers like `rA/rB/rD/Rc`).
  - CPU state layout (`CPUPPCState`, VSR/VSCR offsets).
  - Helper layer (`gen_helper_*`) for semantics too complex or stateful for pure IR.
- **Integration role**:
  - This is the VMX semantic core; op registration files map opcodes to these translator entry points.
  - Connects ISA feature bits (`PPC_ALTIVEC`, `PPC2_ISA300`, `PPC2_ISA310`, etc.) to actual emitted IR behavior.
- **Risks**:
  - **Opcode duality complexity**: `Rc`-bit opcode multiplexing + per-ISA flags can cause subtle decode regressions.
  - **Endianness/indexing traps**: several byte/word element index adjustments depend on host/guest endianness.
  - **Undefined behavior policy**: many instructions intentionally “leave destination unchanged” or log guest errors; correctness depends on matching ISA allowances.
  - **Helper vs gvec divergence**: optimized `gvec` fast paths must stay semantically aligned with helper fallbacks.
- **Study notes**:
  - Start with `GEN_VXFORM*` macro families, then map to concrete `trans_*` for exceptional instructions.
  - Track which ops are pure IR vs helper-backed; that usually indicates complexity and potential bug hotspots.
  - Pay special attention to ISA 3.0/3.1 blocks (`VRL*`, `VINS*`, `VEXTRACT*`, `VDIV*/VMOD*`, `MTVSR*M`, `GER`-adjacent VMX additions).

---

### `sources/virtualization-containers/qemu/target/ppc/translate/vmx-ops.c.inc`
- **Purpose**: Opcode registration table for VMX/Altivec decode. Binds encoded op fields (`opc2/opc3/opc4`) to translator handlers and required feature levels.
- **Important symbols/config**:
  - Registration macros: `GEN_VXFORM`, `_207`, `_300`, `_310`, `_DUAL`, `_DUAL_INV`, `_EXT`, `_EO`.
  - Feature filters in registrations (`PPC_ALTIVEC`, `PPC2_ALTIVEC_207`, `PPC2_ISA300`, `PPC2_ISA310`).
  - Dual registrations for shared encodings across ISA generations (e.g., legacy Altivec vs newer BCD/crypto/extract forms).
- **Dependencies**:
  - Consumes handler names implemented in `vmx-impl.c.inc`.
  - Relies on core decoder macros (`GEN_HANDLER*`, `GEN_OPCODE_DUAL`) from PPC translation infrastructure.
- **Integration role**:
  - Acts as decode-routing metadata layer; without this table, `trans_*` logic in impl file is unreachable.
  - Encodes architectural evolution (same encoding, different meaning by ISA level) at decode time.
- **Risks**:
  - Mis-specified invalid masks or feature flags can silently route to wrong instruction semantics.
  - Dual/opc4-expanded forms increase collision risk and maintenance burden when adding new ISA variants.
- **Study notes**:
  - Read alongside `vmx-impl.c.inc`: verify every registered symbolic handler has expected implementation and gating.
  - Use this file as the “what decodes where” map; use impl file as the “what it does” map.

---

### `sources/virtualization-containers/qemu/target/ppc/translate/vsx-impl.c.inc`
- **Purpose**: Implements VSX translation logic (scalar/vector FP, data movement, permute/logical ops, quad-precision conversions, ISA 3.1 matrix/accumulator operations, varied load/store forms).
- **Important symbols/config**:
  - VSR/ACC access primitives: `get_cpu_vsr`, `set_cpu_vsr`, `gen_vsr_ptr`, `gen_acc_ptr`.
  - Load/store families: `do_lxs/do_stxs`, `do_lstxv`, `do_lstxsd`, `do_lstxssp`, PLS-prefixed forms.
  - Arithmetic/compare/conversion helpers via large macro families `GEN_VSX_HELPER_*`; many delegate to `gen_helper_*`.
  - Bit-level exponent/significand ops (`xsxexp*`, `xsiexp*`, `xsxsig*`, `xviexp*`, `xvxexp*`, `xvxsig*`).
  - ISA 3.1 matrix extensions: `XXMFACC/XXMTACC/XXSETACCZ`, `do_ger` + `XVI*/XVF*/XVBF*GER*`.
- **Dependencies**:
  - Shared translator infrastructure (`DisasContext`, decode arg structs, TCG APIs, memory access helpers).
  - VSX/Altivec/FPU enable flags (`vsx_enabled`, `altivec_enabled`, `fpu_enabled`) and exception paths.
  - Helper implementations for complex IEEE-754 and matrix behavior.
- **Integration role**:
  - Main semantic backend for VSX instructions registered in `vsx-ops.c.inc`.
  - Bridges classic scalar FP, vector FP, and newer MMA-like operations within unified VSR state handling.
- **Risks**:
  - **Feature gate nuance**: some ops allow VSR<32 via FPU/VSX, VSR>=32 via Altivec; gating logic is easy to break.
  - **Endian/data-layout sensitivity**: especially in load/store and byte-reverse instructions.
  - **Alias hazards**: explicit care for overlap cases (`xt == xa/xb`) exists in spots; missing checks elsewhere could corrupt results.
  - **Complex immediate semantics**: ops like `XXEVAL`, `XVTSTDC*`, insert/extract paths have nontrivial edge behavior.
- **Study notes**:
  - First map helper-heavy macro-generated functions, then focus on hand-written special cases.
  - Keep a matrix of instruction family vs requirement (`REQUIRE_VSX`, `REQUIRE_VECTOR`, `REQUIRE_INSNS_FLAGS2`) to validate enablement behavior.
  - For ISA 3.1, study `do_ger` and ACC comments: ACC is currently aliased to VSR slices by architectural note.

---

### `sources/virtualization-containers/qemu/target/ppc/translate/vsx-ops.c.inc`
- **Purpose**: VSX opcode registration table, including XX-form and X-form variants, opcode-space expansions, and ISA-level gating.
- **Important symbols/config**:
  - Registration macros: `GEN_XX1FORM`, `GEN_XX2FORM`, `GEN_XX3FORM`, `GEN_XX2IFORM`, `GEN_XX3FORM_DM`, `GEN_VSX_XFORM_300*`, `GEN_VSX_Z23FORM_300`.
  - Extensive multi-encoding expansion via `opc2|lane`, `opc3|subform`, and EO (`opc4`) variants.
  - Conditional PPC64-only registrations (`#if defined(TARGET_PPC64)`).
- **Dependencies**:
  - Binds symbolic handlers implemented in `vsx-impl.c.inc`.
  - Uses core decoder registration primitives `GEN_HANDLER_E`, `GEN_HANDLER2_E`, `GEN_HANDLER_E_2`.
- **Integration role**:
  - Decode front door for VSX: determines which semantic function runs for each encoded instruction form and ISA generation.
  - Encodes packed registration patterns for huge VSX opcode surface, reducing manual repetition.
- **Risks**:
  - Macro-heavy expansion can hide mistakes (wrong opcode field, wrong ISA flag, wrong invalid mask).
  - PPC64 guards can create platform drift if impl behavior changes but registration parity is missed.
- **Study notes**:
  - Treat as a structured index: locate a mnemonic here, then jump to implementation in `vsx-impl.c.inc`.
  - Verify forms with many generated variants (`XX3FORM_DM`, `Z23FORM`) against spec bit layouts during debugging.

