# Research: sources/base-system/glibc/sysdeps/i386/i586/submul_1.S

Source group: `group-002715-a28a8626df37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/add_n.S`
- Purpose: i586-tuned `__mpn_add_n` adds two same-length limb arrays and writes sum; returns final carry (`0/1` in `%eax`).
- Important symbols/config: stack arg offsets (`RES/S1/S2/SIZE`), heavy use of `adcl` carry chain, 8-limb unrolled main loop plus remainder loop.
- Dependencies: `sysdep.h`, `asm-syntax.h`, glibc/GMP calling and `ENTRY/END` + CFI macros.
- Integration role: core multi-precision primitive used by higher bigint arithmetic paths in the i386/i586 sysdeps variant.
- Risks: correctness depends on carry flag lifetime; fragile to instruction reordering/editing; assumes `SIZE > 0`.
- Study notes: compare with `sub_n.S` for symmetric borrow design; trace `%ebp` as “next source limb” preload.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/addmul_1.S`
- Purpose: `__mpn_addmul_1` computes `res += s1 * limb` across `size` limbs, returning carry-out limb.
- Important symbols/config: register aliases (`res_ptr/s1_ptr/size/s2_limb`), reverse-index loop (`size` negated), `mull` + `adcl`.
- Dependencies: same assembly support headers/macros; GMP limb ABI semantics.
- Integration role: building block for schoolbook multiplication and division helpers.
- Risks: carry propagation split across `%ebp`, `%edx`, and CF is subtle; off-by-one errors likely if loop shape changed.
- Study notes: read alongside `mul_1.S` and `submul_1.S` to see shared kernel pattern.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/isa.h`
- Purpose: declares ISA floor for this sysdeps directory.
- Important symbols/config: `#define MINIMUM_ISA 586`.
- Dependencies: included by ISA-selection/build logic.
- Integration role: gates this directory to Pentium-class (i586+) builds.
- Risks: mismatch with build dispatch could select wrong implementation set.
- Study notes: tiny but central to sysdeps resolution hierarchy.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/lshift.S`
- Purpose: `__mpn_lshift` left-shifts limb vector by `CNT` bits, supports overlap-safe behavior, returns carry limb.
- Important symbols/config: normal path (`shldl`), special shift-by-1 path using `adcl`/carry rotation, overlap checks decide traversal direction.
- Dependencies: `sysdep.h`, `asm-syntax.h`, GMP shift contract.
- Integration role: used by normalization, multiply/divide helpers, and bit operations.
- Risks: overlap logic and direction choice are correctness-critical; carry preservation relies on using `leal` in key places.
- Study notes: special-case path is performance-motivated and separate from generic shift-count flow.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/memcopy.h`
- Purpose: overrides i386 word-copy macros with Pentium-optimized inline asm for forward/backward 32-byte blocks.
- Important symbols/config: redefines `WORD_COPY_FWD` and `WORD_COPY_BWD`; unrolled 8x32-bit transfers, cache-line “allocate” reads.
- Dependencies: base `<sysdeps/i386/memcopy.h>` contract and macro API.
- Integration role: shared macro backend used by higher-level memory movers in this sysdeps family.
- Risks: inline asm constraints/clobbers must stay exact; assumes microarchitectural behavior (old Pentium pipeline/cache policy).
- Study notes: this is macro-level tuning, not a standalone function symbol.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/memcpy.S`
- Purpose: highly optimized `memcpy` for i586, plus fortified `__memcpy_chk` in shared-libc builds.
- Important symbols/config: small/large size split at 32 bytes, alignment prologue, unrolled 32-byte loop, `rep movsb` tails; `USE_AS_MEMPCPY` alters return value/symbol behavior.
- Dependencies: `sysdep.h`, `asm-syntax.h`, glibc fortify hook `__chk_fail`, hidden-def macros.
- Integration role: primary memcpy backend in this ISA subdir; also template for mempcpy variant.
- Risks: no overlap handling (as per memcpy contract); tuning assumptions may underperform on non-Pentium despite correctness.
- Study notes: inspect with `mempcpy.S` include-wrapper to understand code reuse.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/mempcpy.S`
- Purpose: builds `__mempcpy`/`mempcpy` by including `memcpy.S` with macro remapping.
- Important symbols/config: `#define USE_AS_MEMPCPY`, symbol renames (`memcpy -> __mempcpy`, checked variant rename), alias/hidden defs.
- Dependencies: directly depends on `i586/memcpy.S` being macro-parameterized.
- Integration role: zero-duplication wrapper giving mempcpy semantics (return end pointer).
- Risks: tightly coupled to internal macro guards in included file; drift can break symbol/return semantics.
- Study notes: classic glibc “compile once, retarget symbols” pattern.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/memset.S`
- Purpose: optimized `memset`/`bzero`-style filler for i586 with fortified `__memset_chk`.
- Important symbols/config: expands byte to dword pattern in `%eax`, aligns destination, unrolled 32-byte stores, `stosl/stosb` tails.
- Dependencies: `sysdep.h`, `asm-syntax.h`, fortify `__chk_fail`.
- Integration role: core byte-fill primitive for libc and callers.
- Risks: threshold/alignment logic is delicate; relies on `cld` and correct direction flag assumptions.
- Study notes: comments note <36-byte fast-path bypass because block loop assumptions do not hold for tiny ranges.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/mul_1.S`
- Purpose: `__mpn_mul_1` computes `res = s1 * limb` across limbs, returning high carry limb.
- Important symbols/config: reverse-index traversal, `mull`, carry held in `%ebp`/CF.
- Dependencies: same GMP assembly scaffolding headers/macros.
- Integration role: primitive for bigint multiplication layers.
- Risks: carry/loop termination (`size` from negative to zero) easy to mis-edit.
- Study notes: structurally near-identical to `addmul_1` minus add-to-existing-res step.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/rshift.S`
- Purpose: `__mpn_rshift` right-shifts limb vector by `CNT` bits with overlap-safe behavior; returns shifted-out bits limb.
- Important symbols/config: normal path uses `shrdl`; special shift-by-1 path uses `rcrl`; overlap checks choose safe traversal.
- Dependencies: `sysdep.h`, `asm-syntax.h`, GMP bit-shift API.
- Integration role: counterpart to `lshift.S` for normalization and bit extraction flows.
- Risks: carry flag choreography across loops is fragile; special-case path complexity increases maintenance risk.
- Study notes: compare one-to-one with `lshift.S`; they are mirror designs with direction/instruction differences.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/stpcpy.S`
- Purpose: defines `__stpcpy`/`stpcpy` by reusing i586 `strcpy.S`.
- Important symbols/config: `USE_AS_STPCPY`, `STRCPY __stpcpy`, weak alias/public + hidden defs.
- Dependencies: includes `<sysdeps/i386/i586/strcpy.S>`.
- Integration role: wrapper enabling shared implementation with different return semantics.
- Risks: correctness tied to conditional branches in included `strcpy.S` for stpcpy return value.
- Study notes: minimal file; behavior lives in included source.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/strchr.S`
- Purpose: optimized `strchr` using word-at-a-time “magic” tests for zero byte and target byte.
- Important symbols/config: `magic=0xfefefeff`, alignment prologue, heavily scheduled dual-pipeline loop, weak alias `index`.
- Dependencies: `sysdep.h`, `asm-syntax.h`, glibc alias/hidden macros.
- Integration role: hot-path string scan in libc’s i586 string routines.
- Risks: very complex control flow and flag-dependent arithmetic; high regression risk from minor edits.
- Study notes: algorithm interleaves NUL-detection and match-detection; comments are essential to follow intent.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/strcpy.S`
- Purpose: shared implementation for `strcpy` and `stpcpy` (via macro switch), optimized for i586.
- Important symbols/config: `magic=0xfefefeff` word scanning, byte alignment prologue (`Src0..Src3`), conditional `USE_AS_STPCPY` return handling.
- Dependencies: `sysdep.h`, `asm-syntax.h`, wrapper files (`stpcpy.S`) define mode.
- Integration role: central copy-until-NUL primitive, reused for two APIs.
- Risks: tricky zero-byte detection math and mixed byte/word writes; overlap is undefined per API but accidental assumptions could leak.
- Study notes: study end labels `L(end)/L(end2)` for subtle return-pointer differences.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/strlen.S`
- Purpose: optimized `strlen` with alignment peel + repeated magic-word zero-byte detection.
- Important symbols/config: `magic=0xfefefeff`, unrolled four-word probe per loop, final byte-resolution stage.
- Dependencies: `sysdep.h`, `asm-syntax.h`.
- Integration role: foundational string-length primitive used broadly in libc/user code.
- Risks: flag-dependent arithmetic for zero detection is non-obvious; easy to break with refactors.
- Study notes: embedded comments explain proof intuition for magic-bit method; useful for verification.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/sub_n.S`
- Purpose: `__mpn_sub_n` subtracts same-length limb vectors (`s1 - s2`) and returns final borrow (`0/1`).
- Important symbols/config: same structure as `add_n.S` but `sbbl` chain; 8-limb unrolled core + remainder.
- Dependencies: GMP assembly framework headers/macros.
- Integration role: core bigint subtraction primitive.
- Risks: borrow flag lifetime across loop transitions; assumes `SIZE > 0`.
- Study notes: near mirror of `add_n.S`; diffing them is efficient for understanding both.

## FILE: `sources/base-system/glibc/sysdeps/i386/i586/submul_1.S`
- Purpose: `__mpn_submul_1` computes `res -= s1 * limb` across limbs, returning final borrow/carry limb.
- Important symbols/config: reverse-index loop, `mull`, combine multiply carry and subtraction borrow via CF + `%ebp/%edx`.
- Dependencies: same GMP sysdep assembly helpers.
- Integration role: used in multi-precision division/reduction style inner loops.
- Risks: dual carry/borrow bookkeeping is subtle; loop termination and final `adcl` return path are easy bug points.
- Study notes: best read as `addmul_1` with subtraction semantics swapped in output accumulation.

