# Research: sources/security/openssl/crypto/ec/asm/ecp_nistz256-sparcv9.pl

Source group: `group-026862-db70a697bba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ec/asm/ecp_nistp384-ppc64.pl`

**Purpose**
- Perl perlasm generator for PPC64 assembly implementing low-level P-384 field ops (mul/square/reduce/diff helpers), including combined `*_mul_reduce` and `*_square_reduce`.

**Important symbols / configuration**
- Wrapper/exported routines: `p384_felem_mul`, `p384_felem_square`, `p384_felem_reduce`, `p384_felem_mul_reduce`, `p384_felem_square_reduce`.
- Internal cores: `_p384_felem_mul_core`, `_p384_felem_square_core`, `_p384_felem_reduce_core`.
- Helper ops for wide limbs: `p384_felem128_mul_by_8`, `p384_felem128_mul_by_2`, `p384_felem_diff128`, `p384_felem_diff_128_64`, `p384_felem_diff64`.
- Uses vector instructions (`mtvsrdd`, `vmsumudm`, `stxv`) plus scalar carry/borrow chains.
- Constant tables in `.data`: `.LConst_two127`, `.LConst_128_two64`, `.LConst_two60`, `.LConst`.

**Dependencies**
- Build-time: `ppc-xlate.pl` (local or `../../perlasm/ppc-xlate.pl`).
- Runtime assumptions: PPC64 with required vector/VSX ops and TOC-based constant access.

**Integration role**
- Backend for OpenSSL EC P-384 arithmetic; this file emits architecture-tuned assembly consumed by EC code paths for scalar/point math performance.

**Risks**
- Very high correctness sensitivity: long carry/borrow chains and manual reductions are easy to break.
- Architecture coupling (TOC addressing, ABI save/restore, vector ISA availability).
- Constant table mismatch or limb-layout misunderstandings would silently corrupt field results.

**Study notes**
- Reduction logic in `_p384_felem_reduce_core` is central: it folds 13-limb wide values into 7-limb felem with custom shift/add/sub schedules.
- `*_mul_reduce`/`*_square_reduce` stage through stack scratch and call core+reduce in sequence.
- Good audit anchors: limb bounds invariants, masking widths (56-bit segments), and constant meanings vs P-384 reduction identities.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistp521-ppc64.pl`

**Purpose**
- Perl generator for PPC64 vectorized P-521 field multiply and square primitives.

**Important symbols / configuration**
- Exports: `p521_felem_mul`, `p521_felem_square`.
- Code-generation helpers: `startproc/endproc`, `push_vrs/pop_vrs`, `load_vrs/store_vrs`.
- Uses vector multiply-sum (`vmsumudm`) and lane permutation (`xxpermdi`) heavily.
- Processes 9-limb operands (`v45..v53`/`v35..v43`) and produces 9 vector outputs (`v55..v63`).

**Dependencies**
- Build-time: `ppc-xlate.pl`.
- ISA dependence on PPC64 vector/VSX instruction set.

**Integration role**
- Supplies fast field mul/square kernels for OpenSSL’s P-521 EC backend.

**Risks**
- Dense hand-scheduled vector expression graph is hard to validate or modify.
- Register-save protocol correctness (vector register spill/restore) is ABI-critical.
- Any limb-order mistake in `xxpermdi` patterns can produce subtle arithmetic corruption.

**Study notes**
- Structure is “generated assembly text” with small Perl helpers; easiest review path is emitted asm, not Perl scaffolding.
- Multiplication and squaring share broad pattern but differ in doubling/cross-term handling.
- No reduction shown here; expected to pair with higher-level reduction/canonicalization code elsewhere.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-armv4.pl`

**Purpose**
- ARMv4 perlasm generator for NIST P-256 “nistz256” backend: field arithmetic, Montgomery mul/sqr, point add/double/add_affine, and table scatter/gather.

**Important symbols / configuration**
- Precomputation emitter: reads `ecp_nistz256_table.c`, transforms into `ecp_nistz256_precomputed` byte-interleaved layout.
- Core arithmetic exports: `ecp_nistz256_{to_mont,from_mont,mul_mont,sqr_mont,add,sub,neg,div_by_2,mul_by_2,mul_by_3}`.
- Point ops: `ecp_nistz256_point_double`, `ecp_nistz256_point_add`, `ecp_nistz256_point_add_affine`.
- Window-table helpers: `scatter/gather_w5`, `scatter/gather_w7`.
- Conditional optional NEON path is present but gated (`if (0)` disabled block in generator).

**Dependencies**
- Build-time: `arm-xlate.pl`; input table file `ecp_nistz256_table.c`.
- ABI/ISA handling for ARM/Thumb interop, manual register-save conventions.

**Integration role**
- Full high-performance EC P-256 engine for 32-bit ARM, including scalar-mul precomputation access patterns.

**Risks**
- Extremely large and branch-heavy hand-optimized assembly with inline modular reduction tricks.
- Constant-time properties depend on nuanced masked moves and control-flow in exceptional point cases.
- Table-conversion logic has strict element-count invariant (`64*16*37`), so source table format drift is hazardous.

**Study notes**
- Reduction uses pseudo-Mersenne modulus shape to replace generic reduction with adds/subs.
- Many helpers rely on internal calling conventions (register-resident limbs), not just C ABI.
- Point routines mirror formulas from C reference; comparing with `ecp_nistz256.c` is useful for verification.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-armv8.pl`

**Purpose**
- ARMv8/AArch64 perlasm generator for P-256 nistz backend, including field ops, point ops, order arithmetic, and scatter/gather.

**Important symbols / configuration**
- Same table conversion pipeline to `ecp_nistz256_precomputed`.
- Constants: `.Lpoly`, `.LRR`, `.Lone_mont`, `.Lone`, `.Lord`, `.LordK`.
- Core routines: `__ecp_nistz256_mul_mont`, `__ecp_nistz256_sqr_mont`, add/sub/div helpers.
- High-level exports: field ops, `point_double`, `point_add`, `point_add_affine`.
- Extra order-field routines: `ecp_nistz256_ord_mul_mont`, `ecp_nistz256_ord_sqr_mont`.
- Uses pointer-auth related macros (`AARCH64_SIGN_LINK_REGISTER`, validation macros).

**Dependencies**
- Build-time: `arm-xlate.pl`, `ecp_nistz256_table.c`.
- Runtime: AArch64 ISA assumptions and OpenSSL arch macro environment.

**Integration role**
- Primary high-performance P-256 backend for ARM64, with separate scalar-order arithmetic acceleration.

**Risks**
- Heavy reliance on carry chains (`adds/adcs/sbcs`) and constant-time conditional select (`csel`).
- Subtle correctness/security coupling in exceptional point handling and conditional moves.
- Macro/assembler-environment mismatch could break pointer-auth prologue/epilogue handling.

**Study notes**
- Clear split between arithmetic cores and point-formula orchestration.
- Reduction trick closely parallels other nistz backends but tuned for 64-bit limb width.
- Order arithmetic (`.Lord*`) is separate from field modulus logic; keep domains distinct during review.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-ppc64.pl`

**Purpose**
- PPC64 perlasm generator for P-256 nistz backend: field Montgomery arithmetic, point ops, order ops, scatter/gather, plus precompute-table emission.

**Important symbols / configuration**
- Emits `ecp_nistz256_precomputed` from `ecp_nistz256_table.c`.
- Core routines mirror ARMv8 organization: `__ecp_nistz256_{mul,sqr}_mont`, add/sub/div helpers.
- High-level: `point_double`, `point_add`, `point_add_affine`.
- Order arithmetic: `ecp_nistz256_ord_mul_mont`, `ecp_nistz256_ord_sqr_mont`.
- Uses PPC64 ABI metadata snippets after functions (`.byte ...` records).

**Dependencies**
- Build-time: `ppc-xlate.pl`, precompute table source file.
- Runtime: PPC64 integer mul high/low ops, ABI-compliant register save/restore.

**Integration role**
- POWER-optimized implementation for OpenSSL P-256 EC math and scalar-order operations.

**Risks**
- Manual carry/borrow and pseudo-Mersenne reductions are complex and architecture-specific.
- Large stack frames and many callee-saved registers increase maintenance risk.
- Any divergence between table layout producer and gather logic can break scalar multiplication correctness.

**Study notes**
- Arithmetic structure is close to ARMv8 design, translated to PPC idioms (`mulld/mulhdu`, `addc/adde/subfe`).
- Conditional-move style in point ops is implemented with mask logic rather than ISA `csel`.
- Good cross-check target: compare generated asm behavior against ARMv8 version for invariant equivalence.

---

## `sources/security/openssl/crypto/ec/asm/ecp_nistz256-sparcv9.pl`

**Purpose**
- SPARCv9 perlasm generator for P-256 nistz backend, including classic integer path and VIS3-optimized path, plus precompute-table emission.

**Important symbols / configuration**
- Emits `ecp_nistz256_precomputed` via same table transformation.
- Generic routines: field ops, montgomery mul/sqr, point ops, scatter/gather.
- VIS3 path: dedicated `*_vis3` arithmetic and point routines with 64-bit carry-aware pseudo-ops.
- Contains `unvis3` encoder helper to emit VIS3 opcodes without requiring assembler VIS flags.

**Dependencies**
- Build-time dependency on `ecp_nistz256_table.c`.
- Runtime dispatch via `OPENSSL_sparcv9cap_P` capability checks (VIS3 + stack model).

**Integration role**
- SPARC-specific acceleration backend with runtime-selected fast path.

**Risks**
- Dual-path maintenance burden (non-VIS + VIS3) can cause behavioral drift.
- Complex manual opcode emission (`.word` for VIS3) is fragile and tooling-sensitive.
- Mixed 32-bit/64-bit carry semantics and conversions create high bug risk.

**Study notes**
- File is unusually rich in portability mechanics (stack-bias handling, runtime feature gating).
- VIS3 path converts between 32-bit limb layout and 64-bit internal math repeatedly.
- `unvis3` is a key portability mechanism; verify emitted opcodes against expected ISA encodings during audits.

