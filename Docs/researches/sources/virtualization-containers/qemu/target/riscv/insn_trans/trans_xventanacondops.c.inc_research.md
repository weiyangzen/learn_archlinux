# Research: sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_xventanacondops.c.inc

Source group: `group-036759-bb3d20f4cf8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_xthead.c.inc`

**Purpose**
- Implements QEMU TCG translation for T-Head vendor RISC-V extensions (`xthead*`) at instruction-lowering time.
- Converts decoded instruction args (`arg_*`) into TCG ops, with per-extension and privilege gating.

**Important symbols / configuration**
- Feature gates: `REQUIRE_XTHEADBA/BB/BS/CMO/CONDMOV/FMEMIDX/FMV/MAC/MEMIDX/MEMPAIR/SYNC`.
- Privilege gates: `REQUIRE_PRIV_MS`, `REQUIRE_PRIV_MSU` (MSU is intentionally no-op macro).
- Address helper: `get_th_address_indexed()` handles `rs1 + (rs2 << imm2)` and optional `zext(rs2[31:0])`.
- Major translation families:
  - `XTheadBa`: `th.addsl1/2/3`.
  - `XTheadBb`: `th_srri/srriw`, bitfield extract (`th.ext/extu`), bit scans (`th.ff0/ff1`), byte reverse (`th.rev/revw`), `th.tstnbz`.
  - `XTheadBs`: `th.tst`.
  - `XTheadCmo`: many cache ops emitted as permission-checked no-op translators (`NOP_PRIVCHECK`).
  - `XTheadCondMov`: `th.mveqz`, `th.mvnez` via `tcg_gen_movcond_tl`.
  - `XTheadFMemIdx/Fmv`: indexed FP load/store + halfword moves between GPR/FPR.
  - `XTheadMac`: multiply-accumulate/subtract variants (`mula/muls/...w/...h`).
  - `XTheadMemIdx/MemPair`: indexed and incrementing scalar loads/stores, pair loads/stores.
  - `XTheadSync`: fence/sync behavior, TB exit for local barrier semantics.

**Dependencies**
- QEMU RISC-V translator internals: `DisasContext`, register helpers (`get_gpr`, `dest_gpr`, `gen_set_gpr`), ISA checks (`REQUIRE_64BIT`, `REQUIRE_FPU`, `REQUIRE_EXT`).
- TCG primitives: integer shifts/arithmetic, load/store ops, bit ops, conditional move, TB exit.
- Memory op helpers: `MemOp`, `mo_endian()`, `memop_size()`.

**Integration role**
- Included into RISC-V instruction translation build; each `trans_*` function is invoked by decoder-generated dispatch for matching opcodes.
- Returns `false` for illegal/unavailable instructions so upstream translator can raise proper illegal-instruction behavior.

**Risks / edge cases**
- Privileged cache-management ops are mostly translation no-ops (except checks), which may under-model hardware-visible effects.
- Correctness depends on `ctx->ol` mutation in some ops (`*_w`, MAC variants); wrong ordering elsewhere could mis-handle XLEN-sensitive semantics.
- Aliasing constraints are manually enforced in some paths (e.g., load-inc, load-pair), easy to regress if refactored.
- `th.sync*` modeled via TB exit; conservative but may differ from microarchitectural nuances.

**Study notes**
- Good reference for QEMU pattern: `REQUIRE_*` gate → shared generator helper → tiny `trans_*` wrappers.
- Compare `gen_load_idx`/`gen_store_idx` and FP variants to understand consistent indexed-address modeling.
- `NOP_PRIVCHECK` macro is key for “architecturally present but behaviorally minimal” instruction handling.

---

## FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_xventanacondops.c.inc`

**Purpose**
- Adds translation for XVentanaCondOps extension mask operations.

**Important symbols / configuration**
- `trans_vt_maskc()` lowers to `gen_logic(..., gen_czero_eqz)`.
- `trans_vt_maskcn()` lowers to `gen_logic(..., gen_czero_nez)`.
- No local extension-gating macro appears in this file.

**Dependencies**
- Relies on shared logic-lowering helpers (`gen_logic`) and conditional-zero generators (`gen_czero_eqz`, `gen_czero_nez`) defined elsewhere.

**Integration role**
- Minimal include that plugs Ventana conditional-mask opcodes into normal arithmetic/logic translation flow.

**Risks / edge cases**
- Feature/ISA availability checks must be enforced by decode tables or external guards since this file itself does not check `ctx->cfg_ptr`.
- Semantics are fully delegated to shared helpers; bugs there affect both ops.

**Study notes**
- Useful example of very thin translator shims when semantics already exist in reusable primitives.

---

## FILE: `sources/virtualization-containers/qemu/target/riscv/insn_trans/trans_zilsd.c.inc`

**Purpose**
- Implements translation for `Zilsd` and compressed `Zclsd` 64-bit load/store-on-RV32 extensions.

**Important symbols / configuration**
- Feature gates: `REQUIRE_ZILSD`, `REQUIRE_ZCLSD`.
- RV32-only enforcement: `REQUIRE_32BIT(ctx)` in all public translators.
- Core helpers:
  - `gen_load_i64()`: loads 64-bit memory into register pair (`rd`, `rd+1`), requires even `rd`.
  - `gen_store_i64()`: stores register pair (`rs2`, `rs2+1`) as 64-bit, requires even `rs2`.
- Special-case behavior:
  - Load to `rd==0`: early return after load (no architectural GPR writeback).
  - Store from `rs2==0`: emits constant zero 64-bit store.
  - `trans_zclsd_ldsp()` explicitly rejects `rd==0`.

**Dependencies**
- QEMU translator/register helpers and TCG i64 ops (`qemu_ld_i64`, `qemu_st_i64`, `extr`, `concat`).
- Endianness integration via `MO_SQ | mo_endian(ctx)`.

**Integration role**
- Bridges RV32 register-pair ABI semantics into backend 64-bit memory accesses for these ISA extensions.
- Separate entrypoints for base and compressed forms, sharing common pair-load/store generators.

**Risks / edge cases**
- Pair register parity checks are critical; any decode mismatch could silently mis-handle odd registers.
- `rd==0`/`rs2==0` special paths must align with ISA text; subtle if spec interpretation changes.
- Compressed `ldsp` additional `rd!=0` rule is easy to miss in future refactors.

**Study notes**
- Good model for implementing “wide data on narrow XLEN” via pair registers and temporary i64 values.
- Compare this pattern against other RV32 doubleword emulation paths for consistency.

