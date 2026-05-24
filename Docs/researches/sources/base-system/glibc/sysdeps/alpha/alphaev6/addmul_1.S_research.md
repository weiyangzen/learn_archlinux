# Research: sources/base-system/glibc/sysdeps/alpha/alphaev6/addmul_1.S

Source group: `group-002637-5b2c5e25dccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/Implies`
- **Purpose:** Declares sysdeps inheritance: `alphaev6` reuses definitions from `alpha/alphaev5` unless overridden.
- **Important configuration:** Single line `alpha/alphaev5` is a build-time selection rule in glibc’s sysdeps resolver.
- **Dependencies:** glibc sysdeps directory ordering/selection mechanism.
- **Integration role:** Ensures EV6 gets EV5 baseline implementations plus EV6-specific replacements in this directory.
- **Risks:** Wrong inheritance ordering can silently select suboptimal or incompatible assembly.
- **Study notes:** When behavior is unclear for EV6, check EV5 files first, then EV6 overrides.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/addmul_1.S`
- **Purpose:** EV6-tuned `__mpn_addmul_1`: multiply limb vector `s1` by one limb `s2_limb`, add into `res`, return carry limb.
- **Important symbols/configuration:**  
  - Entry: `__mpn_addmul_1`.  
  - Inputs in `$16..$19` (`res_ptr`, `s1_ptr`, `size`, `s2_limb`).  
  - Small-size path (`size < 8`) and large unrolled software-pipelined path (`$Large`, `$Lunroll`, `$Loop`).
  - Uses `mulq`/`umulh` + `cmpult` carry propagation.
- **Dependencies:** Alpha EV6 scheduling assumptions, integer multiply/high-multiply semantics, ABI callee-save handling in large path.
- **Integration role:** Core low-level primitive for multi-precision arithmetic used by glibc’s imported GMP-style mpn code.
- **Risks:** Extremely schedule-sensitive; edits can break performance or carry correctness. Multiple carry chains (`$0/$4/$20/$21`) are easy to mis-handle.
- **Study notes:** Verify invariants at loop boundaries (`$Lend0a/$Lend1a/$Lend`) and track which register currently holds carry vs high product.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/memcpy.S`
- **Purpose:** EV6-optimized `memcpy`.
- **Important symbols/configuration:**  
  - Entry/exit macros: `ENTRY(memcpy)`, `END(memcpy)`, `libc_hidden_builtin_def(memcpy)`.  
  - Fast paths for co-aligned source/dest; byte head align, quad moves, 64-byte unrolled loop with `wh64`.  
  - Misaligned source path uses `ldq_u`, `extql`, `extqh` to assemble aligned stores.
- **Dependencies:** Alpha ISA unaligned-load and byte-lane ops; `sysdep.h` macros; EV6 pipeline/cluster scheduling assumptions in comments.
- **Integration role:** Architecture-specific backend for libc `memcpy` symbol resolution on Alpha EV6.
- **Risks:** `memcpy` overlap is undefined by C (no memmove safety); misaligned path correctness depends on exact bit extraction/masking.
- **Study notes:** Follow control split: `$both_0mod8`/`$unroll_body` for peak throughput vs `$misaligned`/`$mis_quad` for safety and correctness.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/memset.S`
- **Purpose:** EV6-optimized `memset`.
- **Important symbols/configuration:**  
  - Entry: `ENTRY(memset)`, optional profiling prologue (`#ifdef PROF`).  
  - Builds repeated-byte quadword pattern from `$17` (fill byte).  
  - Distinct paths: `$within_quad`, misaligned first partial, aligned quad loop, unrolled `wh64` block stores, trailing bytes via masked final store.
- **Dependencies:** Alpha mask/insert instructions (`insbl`, `inswl`, `mskql`, `mskqh`, `insqh`), unaligned quad ops (`ldq_u`/`stq_u`), `sysdep.h`.
- **Integration role:** libc’s tuned fill primitive for EV6.
- **Risks:** High instruction-level complexity around first/last partial quad; wrong mask math corrupts boundary bytes.
- **Study notes:** Check pointer/count transformations after misalignment fix-up (`$16/$18/$6`) before analyzing loops.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/stxcpy.S`
- **Purpose:** Internal null-terminated string copy helper used by `strcpy`, `stpcpy`, `strcat`.
- **Important symbols/configuration:**  
  - Symbol: `__stxcpy` with custom calling convention.  
  - Output contract: `t8` marks last byte written; `a0` returns address of last written word.  
  - Co-aligned path (`stxcpy_aligned`) and unaligned path with careful SEGV-avoidance logic.
  - Null-byte detection via `cmpbge zero, word, mask`.
- **Dependencies:** Caller wrappers must honor special register contract; Alpha unaligned and mask/extract ops.
- **Integration role:** Shared backend lets multiple public string APIs avoid duplicated complex alignment/eos logic.
- **Risks:** Fragile ABI contract (nonstandard outputs); unaligned path intentionally avoids over-reading, so control-flow changes can reintroduce fault risk.
- **Study notes:** Track `t10` (null mask) and final partial-store assembly (`zap/zapnot`) to understand correctness guarantees.

### `sources/base-system/glibc/sysdeps/alpha/alphaev6/stxncpy.S`
- **Purpose:** Internal bounded string copy helper (`strncpy`/`stpncpy`/`strncat` backend): copy until N bytes or NUL.
- **Important symbols/configuration:**  
  - Symbol: `__stxncpy`; `a2` (count) must be nonzero on entry.  
  - Additional output contract vs `stxcpy`: returns `t10` end-of-count bit and updated `a2` full-word counter state.
  - Builds `t10` as bit position of final count byte; merges end-of-string and end-of-count handling (`$a_eoc`, `$u_eocfin`).
- **Dependencies:** Same Alpha byte-mask/extract instruction family; wrapper functions depend on register outputs for post-processing/padding semantics.
- **Integration role:** Centralized low-level routine for count-limited string copy behavior, including tricky final-word decisions.
- **Risks:** Highest complexity in mixed EOS/EOC cases and unaligned startup; subtle off-by-one in count biasing would break standards behavior.
- **Study notes:** Start from count normalization in `__stxncpy` (`(count-1)/8` logic) before reading aligned/unaligned loops; verify where `t7` includes EOS only vs EOS|EOC.

