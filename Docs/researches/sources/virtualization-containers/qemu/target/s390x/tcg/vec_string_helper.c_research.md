# Research: sources/virtualization-containers/qemu/target/s390x/tcg/vec_string_helper.c

Source group: `group-036768-5c6024a74383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/s390x/tcg/translate_vx.c.inc`
- **Purpose:** TCG translator for s390x vector ISA opcodes; decodes instruction fields and emits either gvec ops, out-of-line helpers, or manual scalarized TCG for cases gvec cannot model (mixed element scopes/sizes, 128-bit element behavior, CC side effects).
- **Important symbols/config:** `ES_*` element-size aliases; `NUM_VEC_*` macros; `read_vec_element_*`/`write_vec_element_*`; `get_vec_element_ptr_i64`; `gen_gvec_*` wrappers hardcoding 16-byte vectors; 128-bit adapters `gen_gvec128_3_i64`/`gen_gvec128_4_i64`; frequent spec checks via `gen_program_exception(..., PGM_SPECIFICATION)`.
- **Dependencies:** `DisasContext`/`DisasOps` decode fields (`get_field`, `s->fields.op2`, `s->insn->data`), TCG APIs (`tcg_gen_*`, `tcg_gen_gvec_*`), s390 feature gates (`s390_has_feat`), and many helper entrypoints from `vec_*_helper.c`.
- **Integration role:** Front-end dispatch layer between decoded s390 vector instructions and back-end execution primitives; chooses fast paths (pure gvec) vs helper calls and enforces architectural validity/CC semantics before runtime helper execution.
- **Risks:** Very high surface area and branching on opcode/feature/mode bits; easy to introduce decode mismatches or wrong CC behavior. 128-bit split-into-2x64 patterns and endian-sensitive element indexing are error-prone. Alias/overlap handling sometimes manual (forward/backward loops), so regressions can be subtle.
- **Study notes:** Track one instruction family end-to-end: `op_*` translator entry -> selected helper or gvec primitive -> helper implementation. Pay special attention to instructions that set CC via helper (`set_cc_static`) and to `*_br`, `*_er`, `*_le*` byte-order variants.

## `sources/virtualization-containers/qemu/target/s390x/tcg/vec.h`
- **Purpose:** Core vector container and element access abstraction for s390x TCG helpers.
- **Important symbols/config:** `S390Vector` union (`doubleword/word/halfword/byte` views); endian remap macros `H1/H2/H4`; typed read/write accessors (`s390_vec_read_element{8,16,32,64}` etc.) plus generic `s390_vec_read_element`/`s390_vec_write_element`.
- **Dependencies:** Host endianness (`HOST_BIG_ENDIAN`), memory-op size constants (`MO_8..MO_64`), GLib assertions.
- **Integration role:** Shared canonical element indexing contract used by all helper files; prevents duplicated endian-index logic.
- **Risks:** Any misuse of `es` or wrong element index silently corrupts vector semantics; asserts catch only debug builds.
- **Study notes:** Understand `H1/H2/H4` first; most helper correctness follows from this mapping.

## `sources/virtualization-containers/qemu/target/s390x/tcg/vec_fpu_helper.c`
- **Purpose:** Runtime helper implementations for vector floating-point arithmetic, compare, convert, classify, min/max, fused operations, and IEEE exception/CC handling.
- **Important symbols/config:** Exception pipeline `check_ieee_exc` + `handle_ieee_exc`; VXC reason codes (`VIC_*`); generic per-width runners `vop{32,64,128}_{2,3}`; macro-generated helper families (`DEF_GVEC_*`); min/max policy enums `S390MinMaxType` and decision functions `vfmin_res`/`vfmax_res`.
- **Dependencies:** SoftFloat (`float*_...` ops, exception flags), CPU state (`env->fpu_status`, `env->fpc`, `env->cc_op`), descriptor bitfields via `simd_data(desc)`.
- **Integration role:** Execution backend for translator `op_vfa/op_vfc/op_vcdg/op_vfma/op_vfmax/op_vftci/...`; centralizes architectural FP behavior not expressible as simple TCG vector ops.
- **Risks:** Exception semantics are intricate (suppression, per-element trap priority, XxC behavior, rounding-mode swaps). NaN/sign-zero/minmax mode handling is spec-sensitive and easy to regress.
- **Study notes:** Validate descriptor bit decoding (`se`, `sq`, `erm`, `XxC`) against translator checks; then audit one instruction per category (convert, compare, FMA, min/max) for CC and trap behavior.

## `sources/virtualization-containers/qemu/target/s390x/tcg/vec_helper.c`
- **Purpose:** Runtime helpers for non-FP vector support ops: bit permutation, partial load/store (`vll`/`vstl`), pack/narrow with saturation and CC variants, and byte permutation.
- **Important symbols/config:** `HELPER(gvec_vbperm)`, `HELPER(vll)`, `HELPER(vstl)`, `DEF_VPK*` macro families (`vpk`, `vpks`, `vpkls`, plus `_cc`).
- **Dependencies:** `vec.h` element helpers, MMU load/store helpers (`cpu_ld*`, `cpu_st*`, `probe_write_access`, `cpu_mmu_index`), wrap-around addressing (`wrap_address`).
- **Integration role:** Called from translator for operations requiring memory fault ordering, saturation accounting, or behavior awkward for direct gvec emission.
- **Risks:** Memory-access ordering/exception behavior in partial loads/stores must match architecture; saturation CC outcomes depend on exact element counts.
- **Study notes:** Compare translator fast paths vs helper fallback for pack instructions (`op_vpk`) to see overlap/alias handling tradeoffs.

## `sources/virtualization-containers/qemu/target/s390x/tcg/vec_int_helper.c`
- **Purpose:** Runtime helpers for integer vector ops not fully lowered to native gvec primitives, including carry/bit-count style operations, polynomial multiply over GF(2), specialized shifts, and multiply-accumulate families.
- **Important symbols/config:** Utility ops (`s390_vec_shl/sar/shr`, `s390_vec_and/equal/is_zero`), macro-generated arithmetic helpers (`DEF_VAVG`, `DEF_VM*`, `DEF_VMA*`, `DEF_VPOPCT`, `DEF_VERIM`, `DEF_VSCBI`), VE2 byte-shift forms (`gvec_vsl_ve2`, `gvec_vsra_ve2`, `gvec_vsrl_ve2`), CC-setting `gvec_vtm`.
- **Dependencies:** `vec.h`, crypto carry-less multiplication (`crypto/clmul.h`), descriptor decode (`simd_data`).
- **Integration role:** Implements helper endpoints selected by translator for elementwise integer operations where custom per-element loops or carry-less math are needed.
- **Risks:** Macro expansion creates many near-duplicate paths; signed/unsigned casting in narrow types can hide bugs. VE2 byte-wise shift semantics are subtle and cross-byte dependent.
- **Study notes:** For correctness reviews, test per-width edge values (min/max, sign boundaries, shift counts 0/63/64/127) and compare helper outputs against scalar reference logic.

## `sources/virtualization-containers/qemu/target/s390x/tcg/vec_string_helper.c`
- **Purpose:** Runtime helpers for vector string/search instructions (`vfae`, `vfee`, `vfene`, `vistr`, `vstrc`, `vstrs`) with optional result-vector and CC-producing variants.
- **Important symbols/config:** Bit-hack primitives `zero_search`/`nonzero_search`, `match_index`, element-mask builders; core engines `vfae`, `vfee`, `vfene`, `vstrc`, `vstrs`; control bits from descriptor (`in`, `rt`, `zs`).
- **Dependencies:** `vec.h` element APIs, descriptor extraction (`simd_data(desc)`), CPU CC state for `_cc` and `vstrs`.
- **Integration role:** Back-end for translator string/compare instructions where architecture defines scan-and-terminate semantics based on element size, zero terminators, and table descriptors.
- **Risks:** CC encoding depends on nuanced precedence between first zero and first match/mismatch; off-by-one in byte/element conversion is a common failure mode. `rt` vs index-return modes follow different stopping rules.
- **Study notes:** Build a truth table for CC outcomes (`0/1/2/3`) per helper with/without `zs`; then map to translator op checks (`op_vfae/op_vfee/op_vfene/op_vistr/op_vstrc/op_vstrs`).

