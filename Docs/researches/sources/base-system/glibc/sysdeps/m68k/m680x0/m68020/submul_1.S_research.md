# Research: sources/base-system/glibc/sysdeps/m68k/m680x0/m68020/submul_1.S

Source group: `group-002780-db43c1b41060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/m68020/addmul_1.S`
- **Purpose:** Implements `__mpn_addmul_1` for m68020: multiply each limb in `s1_ptr` by `s2_limb`, add into `res_ptr`, propagate carry across limbs.
- **Important symbols/config:**
  - Entry/ABI macros: `TEXT`, `ENTRY(...)`, `END(...)`, `R(...)`, `MEM_DISP`, `MEM_POSTINC`, `MEM_PREDEC`.
  - Register map: `a0=res_ptr`, `a1=s1_ptr`, `d2=s1_size`, `d4=s2_limb`; temporaries/carry pipeline in `d0/d1/d3/d5`.
  - Uses `mulul` (32x32->64), `addxl` (extend/carry chain), `dbf` loop with odd/even preconditioning via `eorw #1` + `lsrl #1`.
  - CFI directives keep unwind/debug correctness after `moveml` saves.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, m68020 ISA semantics (especially X/carry behavior), GMP mpn calling convention (stack args, result in data register).
- **Integration role:** Core single-limb multiply-add primitive used by higher mpn multiplication/division routines for big integers.
- **Risks:** Highly flag-dependent; any assembler/CPU variance in `addxl` or `mulul` semantics breaks correctness. Loop-count trick around `dbf`/`subl #0x10000` is subtle and easy to misread or misport.
- **Study notes:** Two-limb unrolled kernel alternates accumulators (`d0`/`d1`) to hide dependency latency; `d5` is a zero register used to fold X-bit into high-part carry.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/m68020/mul_1.S`
- **Purpose:** Implements `__mpn_mul_1`: multiply limb vector `s1_ptr` by scalar `s2_limb`, store product limbs to `res_ptr`, return final carry limb.
- **Important symbols/config:**
  - Same macro/ABI style as above, but saves `d2-d4` only.
  - Register map identical core roles; `d0/d1` alternate as carry/high-part accumulators; `d3` holds current input/product low part.
  - Same odd/even handling and pairwise unrolled loop structure.
  - Final carry normalization: `clrl d3; addxl d3,d0` converts X into final returned carry limb.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, m68020 `mulul` and `addxl`, GMP mpn ABI expectations.
- **Integration role:** Fundamental mpn scalar multiplication primitive, reused by larger multiplication paths and basecase algorithms.
- **Risks:** Correctness tied to exact condition-code flow across interleaved `mulul`/`addxl`; modifications can silently corrupt high limbs.
- **Study notes:** Compared to `addmul_1`/`submul_1`, this version omits memory read-modify-write on destination and writes product limbs directly, simplifying carry path slightly.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/m68020/submul_1.S`
- **Purpose:** Implements `__mpn_submul_1`: multiply `s1_ptr` by `s2_limb`, subtract from `res_ptr` limbwise, propagate borrow/carry chain.
- **Important symbols/config:**
  - Structurally near-identical to `addmul_1`; key arithmetic op is `subl` into destination instead of `addl`.
  - Same register allocation and two-limb unrolled loop with `d0/d1` alternating product/carry state.
  - `d5` cleared and used with `addxl` to absorb X-bit into carry propagation.
  - CFI/unwind metadata parallels other files.
- **Dependencies:** Same as siblings: `sysdep.h`, `asm-syntax.h`, m68020 condition code behavior, GMP mpn ABI/contracts.
- **Integration role:** Base primitive for schoolbook division/reduction-style steps and other mpn code paths needing multiply-subtract updates.
- **Risks:** Borrow handling relies on 68k extend-flag discipline plus interaction between `subl` and subsequent `addxl`; fragile under refactoring or cross-arch translation.
- **Study notes:** Best understood as `addmul_1` with destination update sign flipped; loop/control scaffolding is intentionally shared for performance and maintenance symmetry.

