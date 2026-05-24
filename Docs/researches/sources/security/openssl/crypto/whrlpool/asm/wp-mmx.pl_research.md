# Research: sources/security/openssl/crypto/whrlpool/asm/wp-mmx.pl

Source group: `group-026938-d6fc570ed549`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/whrlpool/asm/wp-mmx.pl`

- **Purpose**
  - PerlAsm generator for 32-bit x86 MMX implementation of Whirlpool block compression: emits `whirlpool_block_mmx`.
  - Optimizes one 64-byte block-at-a-time inner loop with MMX registers and precomputed T-tables.

- **Important symbols / configuration**
  - `*$SCALE=(2)` controls table layout:
    - `2` => 4KB table footprint with many unaligned accesses.
    - `8` => 16KB table footprint with aligned access pattern.
  - Helper subs: `L`, `LL`, `scale`, `row` abstract table emission/indexing based on `SCALE`.
  - Core labels/functions: `whirlpool_block_mmx`, `outerloop`, `round`, `roundsdone`, `alldone`, `table`.
  - Uses 8 MMX regs (`mm0..mm7`) to hold Whirlpool state words; rounds count fixed at 10 (`cmp esi,10`).

- **Dependencies**
  - Requires OpenSSL perlasm backend: `x86asm.pl`.
  - Depends on caller/build glue that invokes this script to generate assembler source.

- **Integration role**
  - Architecture-specific backend for Whirlpool compression in OpenSSL (`crypto/whrlpool`), parallel to C fallback and other asm variants.
  - Implements standard Whirlpool round transform and feed-forward (`L ^= input; L ^= H; H = L`) over `num` chunks.

- **Risks / caveats**
  - **Side-channel exposure**: table lookups are data-dependent; comments acknowledge cache-timing concerns.
  - **MMX state handling**: correctness depends on `emms` before return; omission would break x87/MMX interop.
  - **Microarchitecture tuning is historical**: performance assumptions (P3/P4/K8 era) may no longer hold.
  - **Maintainability**: generated-asm style with rotated register arrays is hard to reason about and easy to break.

- **Study notes**
  - Read as a Whirlpool compression function with two evolving buffers on stack: `K` and `S`.
  - The giant `.table` block includes both T-table data and 10 round constants (`rc[ROUNDS]`) appended at end.
  - PIC setup via local call/pop (`pic_point`) computes runtime table base.

---

### `sources/security/openssl/crypto/whrlpool/asm/wp-x86_64.pl`

- **Purpose**
  - PerlAsm-style x86_64 generator for `whirlpool_block`, mirroring MMX algorithm structure but using GPRs `%r8..%r15` instead of MMX.
  - Targets better performance than compiler-generated code on older x86_64 toolchains.

- **Important symbols / configuration**
  - Argument parsing:
    - `$output` inferred from final arg with extension.
    - `$flavour` inferred from first non-file arg.
    - `$win64` enabled for `nasm|masm|mingw64`/`.asm` outputs.
  - Translation pipeline: opens pipe to `x86_64-xlate.pl` and prints generated code.
  - Main symbol: `$func="whirlpool_block"`, table symbol `.Ltable`.
  - Round structure and state flow match 32-bit version: `outerloop`/`round`/`roundsdone`, fixed 10 rounds.

- **Dependencies**
  - Requires `x86_64-xlate.pl` (local or `../../perlasm/`).
  - Depends on platform assembler syntax selection through xlate/perlasm toolchain.

- **Integration role**
  - Primary 64-bit Whirlpool compression backend for OpenSSL on x86_64.
  - Includes DWARF CFI metadata and, on Win64 builds, explicit SEH/unwind metadata and handler (`se_handler`, `.pdata`, `.xdata`).

- **Risks / caveats**
  - **Side-channel**: same table-lookup timing surface as MMX variant.
  - **Unwind complexity (Win64)**: custom exception/unwind path is subtle; breakage risks crash/debug unwind failures.
  - **Portability fragility**: tightly coupled to perlasm/xlate expectations and assembler dialects.
  - **Aging tuning assumptions**: comments focus on Opteron/EM64T tradeoffs; modern CPUs may prefer different strategies.

- **Study notes**
  - The script deliberately uses some 32-bit subregister operations (`%eax/%ebx` shifts) to avoid costly 64-bit shift behavior on old Intel cores.
  - Data table is duplicated-byte format via `LL` and ends with 10 round constants via `L`.
  - Good comparative read with `wp-mmx.pl`: nearly identical algorithmic skeleton, different register/unwind ABI handling.

