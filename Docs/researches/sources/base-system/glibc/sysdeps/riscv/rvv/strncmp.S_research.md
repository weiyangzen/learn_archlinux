# Research: sources/base-system/glibc/sysdeps/riscv/rvv/strncmp.S

Source group: `group-003000-3af77dd0fc15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `memcpy.S`
- **Purpose:** RVV-accelerated `memcpy` implementation; copies `num` bytes from `src` to `dst` in vector-sized chunks.
- **Key symbols/config:** `MEMCPY` macro alias, register aliases (`dst=a0`, `src=a1`, `num=a2`), `ELEM_LMUL_SETTING m8`, data vector `v0`, `.option arch, +v`.
- **Core logic:** Loop does `vsetvli` with `e8,m8` from remaining `num`, `vle8.v` load, `vse8.v` store, pointer/length update, repeat until `num==0`.
- **Dependencies:** GNU assembler macros from `sysdep.h`/`sys/asm.h`; RVV ISA support at build+run time; RISC-V calling convention.
- **Integration role:** Architecture-specific fast path under `sysdeps/riscv/rvv`, exported as libc builtin definition for `memcpy`.
- **Risks/study notes:** No overlap handling (correct for `memcpy`, not `memmove`); performance sensitive to chosen LMUL (`m8`) and hardware VLEN; relies on repeated `vsetvli` cost/benefit tradeoff.

### `memset.S`
- **Purpose:** RVV-based `memset`; fills `num` bytes at `dst` with byte value from `a1`.
- **Key symbols/config:** `MEMSET`, register aliases, `ELEM_LMUL_SETTING m8`, fill vector `v0`.
- **Core logic:** Initialize vector length and broadcast byte (`vmv.v.x`), then loop `vse8.v` store, decrement `num`, advance pointer, recompute `vl` for tail.
- **Dependencies:** Same assembler macro layer + RVV requirement as above.
- **Integration role:** libc RVV override for `memset`, hidden builtin binding.
- **Risks/study notes:** Byte semantics depend on low 8 bits (as expected); enters loop even for `num=0` but with `vl=0` this should be a no-op; no special alignment path.

### `strcat.S`
- **Purpose:** RVV `strcat` by composing vectorized `strlen(dst)` then vectorized copy of `src` including terminating NUL.
- **Key symbols/config:** `STRCAT`, `ELEM_LMUL_SETTING m1`; masks `v0/v1`; string vectors `v8/v16`; uses `vle8ff.v`, `vfirst.m`, `vmsif.m`.
- **Core logic:**  
  1. Scan `dst` for first NUL using mask compare + `vfirst`.  
  2. Copy `src` chunk-wise; `vmsif` builds mask to store through first NUL inclusively.  
- **Dependencies:** RVV mask/fault-only-first instructions and CSR `vl` reads.
- **Integration role:** RVV-specific optimized `strcat` in glibc string subsystem.
- **Risks/study notes:** `strcat` inherits classic overflow risk if destination buffer is too small; correctness relies on precise `vmsif` “including first set bit” behavior; good candidate for boundary/page-crossing tests.

### `strcmp.S`
- **Purpose:** RVV implementation of lexicographic string compare (`strcmp`).
- **Key symbols/config:** `STRCMP`, `vstr1/vstr2`, masks for NUL and mismatch, `vfirst.m` indices in `temp1/temp2`.
- **Core logic:** Load chunks from both strings, detect first NUL in `str1` and first mismatch between strings; decide which event occurs first; compute scalar difference via `lbu` at decisive index.
- **Dependencies:** RVV compare/mask ops, fault-only-first loads, ABI register aliasing (`result` shares `a0` with `str1`).
- **Integration role:** RVV fast path for libc `strcmp`.
- **Risks/study notes:** Control flow is subtle but intentionally distinguishes “NUL first” vs “mismatch first”; test cases should include equal strings, prefix relations, high-bit bytes (`unsigned char` behavior), and page-boundary strings.

### `strcpy.S`
- **Purpose:** RVV `strcpy` copying `src` to `dst` through the terminating NUL.
- **Key symbols/config:** `STRCPY`, `ELEM_LMUL_SETTING m1`, `vle8ff.v`, NUL mask + `vmsif` masked store.
- **Core logic:** Repeated vector load from `src`; find NUL position; store bytes to `dst` only up to and including first NUL in chunk; loop until NUL found.
- **Dependencies:** RVV masked store semantics and fault-only-first load behavior.
- **Integration role:** libc RVV override for `strcpy`.
- **Risks/study notes:** Standard `strcpy` safety caveat (destination must be large enough); mask-generation correctness is central (must include NUL byte); validate with short, long, and exact-chunk-boundary strings.

### `strlen.S`
- **Purpose:** RVV-based `__strlen`/`strlen` length scan.
- **Key symbols/config:** `STRLEN` defaults to `__strlen`; weak alias to `strlen`; `ELEM_LMUL_SETTING m2`; NUL mask in `v2`.
- **Core logic:** Chunk scan with `vle8ff.v`; use `vfirst` to find NUL within current vector; accumulate pointer progress and compute `(end_ptr - start_ptr)` into `a0`.
- **Dependencies:** RVV compare/mask ops, CSR `vl`, glibc aliasing macros (`weak_alias`, hidden builtin def).
- **Integration role:** Provides both internal and public symbol path for RVV string-length primitive.
- **Risks/study notes:** Arithmetic is register-alias-heavy (`result`/`str` sharing `a0`); worth stepping through with concrete values when auditing to avoid off-by-one misunderstandings.

### `strncmp.S`
- **Purpose:** RVV-limited comparison up to `length` bytes (`strncmp`).
- **Key symbols/config:** `STRNCMP`, `length=a2`, `ELEM_LMUL_SETTING m1`; mask-or combination of NUL and mismatch events.
- **Core logic:** For each vector chunk (bounded by remaining `length`): load both strings, mark NULs and mismatches, OR masks, find first event; if none and length remains, continue; otherwise compute scalar difference at event index.
- **Dependencies:** RVV mask logic (`vmor.mm`, `vfirst.m`), fault-only-first loads, scalar fallback loads for final diff.
- **Integration role:** RVV specialization for bounded string compare in libc.
- **Risks/study notes:** **Potential correctness hazard:** when `length` is exhausted with no mismatch/NUL in the final chunk, control can fall to `L(end_loop)` with `temp1==-1`, leading to pointer decrement and out-of-range read. This path needs confirmation against upstream tests/patches.

