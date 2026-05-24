# Research: sources/security/openssl/crypto/sm3/asm/sm3-riscv64-zvksh.pl

Source group: `group-026926-231afadbcd23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/sm3/asm/sm3-armv8.pl`
- **Purpose:** Perl perlasm generator for AArch64 SM3 block compression using Armv8 SM3 instructions; emits `ossl_hwsm3_block_data_order`.
- **Important symbols/config:**
  - Core generators: `msg_exp`, `round`, `qround`.
  - Runtime-generated constants at `.Tj` / `_sm3_consts` (`0x79cc4519`, `0x9d8a7a87`).
  - Endianness handling via `rev32` on input and `rev64`/`ext` on state load/store.
  - Linux-specific constant addressing path: `adrp + add` when `$flavour =~ /linux64/`, else `adr`.
  - Custom opcode emitters `unsm3part`, `unsm3ss1`, `unsm3tt` convert mnemonics to `.inst`.
- **Dependencies:** `arm-xlate.pl` (local or `../../perlasm`), Armv8 SM3 ISA support in assembler/CPU, `arch/arm_arch.h`.
- **Integration role:** Architecture-specific fast path for OpenSSL SM3 compression; hooks into the common SM3 context update pipeline by exporting `ossl_hwsm3_block_data_order`.
- **Risks/attention points:**
  - Heavy reliance on manual opcode encoding; regex/register parsing mistakes would silently corrupt instructions.
  - ABI/endianness coupling is strict; little-endian conversion path is conditional and easy to break.
  - No runtime CPU check here; dispatch correctness must happen elsewhere.
- **Study notes:** `qround` batches 4 rounds and optionally message expansion, matching SM3 structure while minimizing scalar control overhead.

### `sources/security/openssl/crypto/sm3/asm/sm3-riscv64-zbb.pl`
- **Purpose:** Perl generator for RV64 SM3 compression without dedicated crypto SM3 instructions, using Zbb bit-manipulation (`ossl_sm3_block_data_order_zbb`).
- **Important symbols/config:**
  - Logical primitives: `FG0`, `FF1`, `GG1`, permutations `P0`, `P1`.
  - Message schedule helpers: `load`, `store`, `EXPAND` with 16-word ring buffering split between stack and saved regs (`W9..W15`).
  - Round templates: `SM3ROUND1` (rounds 0–15) and `SM3ROUND2` (16–63).
  - `loadMsgRev32` handles byte-order conversion from input block.
  - Constant table `SM3K` in `.rodata` stores per-round rotated `Tj` values.
- **Dependencies:** Perl `riscv` perlasm module, RV64I + Zbb (`roriw`, `rev8`, etc.).
- **Integration role:** Portable RISC-V optimized fallback/fast path when vector crypto SM3 extension is unavailable.
- **Risks/attention points:**
  - Very large unrolled body; maintenance/regression risk is high.
  - Stack/register pressure is tight; ABI preservation correctness is critical.
  - Correctness depends on precise 32-bit word semantics (`addw`, `roriw`, post-`rev8` shifts).
- **Study notes:** The design trades code size for throughput by full unrolling and avoiding loop control inside the 64 rounds.

### `sources/security/openssl/crypto/sm3/asm/sm3-riscv64-zvksh.pl`
- **Purpose:** Perl generator for RV64 vector-crypto SM3 path using `Zvksh` (and `Zvkb`) with VLEN-adaptive execution (`ossl_hwsm3_block_data_order_zvksh`).
- **Important symbols/config:**
  - Runtime VLEN branch: specialized paths for Zvl128, Zvl256, Zvl512.
  - Uses vector SM3 ops `vsm3c_vi` (compression rounds) and `vsm3me_vv` (message expansion).
  - Zvl512 path processes two blocks together and uses indexed gather/reorder tables `ORDER_BY_ZVL512_DATA` and `ORDER_BY_ZVL512_EXP`.
  - Single-block path (`..._single`) handles 128/256-bit vector lengths with slide/gather sequencing.
- **Dependencies:** Perl `riscv` module; ISA requirements explicitly documented: RV64I + V (VLEN>=128) + Zvkb + Zvksh.
- **Integration role:** Primary high-performance RISC-V SM3 backend on vector-crypto capable CPUs; same SM3_CTX/state interface as other backends.
- **Risks/attention points:**
  - Complex lane choreography (`vslide*`, `vrgather`, indexed loads) is correctness-sensitive.
  - VLEN dispatch assumptions must match platform ABI/toolchain behavior.
  - Table-driven reordering in `.rodata` is brittle to accidental edits.
- **Study notes:** Good example of multi-path vector kernel design: wide (2-block) Zvl512 kernel plus conservative single-block fallback in one function.

### `sources/security/openssl/crypto/sm3/asm/sm3-x86_64.pl`
- **Purpose:** Perl generator for x86_64 SM3 using Intel SM3-NI instructions (`vsm3msg1`, `vsm3msg2`, `vsm3rnds2`) with AVX2-era toolchain gating.
- **Important symbols/config:**
  - Feature/toolchain detection via assembler/compiler version probes (`GNU as`, `NASM`, `LLVM/clang`).
  - Main generated function: `ossl_hwsm3_block_data_order`.
  - Helpers: `sm3msg` (message schedule words) and `sm3rounds4` (4-round compression step).
  - `SHUFF_MASK` for endian byte shuffles on input.
  - Dual emission mode:
    - Native mnemonics when assembler supports SM3 instructions.
    - Byte-encoded fallback via `sm3op` when mnemonics unsupported.
  - Windows x64 ABI handling preserves `xmm6..xmm12`.
- **Dependencies:** `x86_64-xlate.pl`, assembler/compiler version probing via `$ENV{CC}`/`nasm`, SM3-capable CPU at runtime (dispatch external).
- **Integration role:** x86_64 accelerated SM3 compression backend; exports same `ossl_hwsm3_block_data_order` symbol used by OpenSSL dispatch.
- **Risks/attention points:**
  - Build-environment probing is heuristic and may mis-detect unusual toolchains.
  - Manual opcode byte encoding path is fragile if register parsing or encodings drift.
  - Fallback stub emits `ud2` when unsupported (`ossl_hwsm3_block_data_order` trap), so higher-level capability gating must be correct.
- **Study notes:** This file is both an optimization kernel and a compatibility layer bridging assembler capability gaps.

