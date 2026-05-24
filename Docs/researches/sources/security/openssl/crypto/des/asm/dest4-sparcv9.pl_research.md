# Research: sources/security/openssl/crypto/des/asm/dest4-sparcv9.pl

Source group: `group-026852-16a003e0d6c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/des/asm/crypt586.pl`

- **Purpose:** Perl/perlasm generator for an x86 DES core named `fcrypt_body`, tuned for old 586-class CPUs and likely used by `fcrypt`-style DES workflows.
- **Important symbols/config:** `fcrypt_body`, `D_ENCRYPT`, `FP_new`, `IP_new`, `R_PERM_OP`, external `DES_SPtrans`; register convention fixes `$L=edi`, `$R=esi`; position-independent table load via `picmeup`.
- **Dependencies:** `x86asm.pl` perlasm backend; external symbol `DES_SPtrans` supplied elsewhere; uses perlasm helpers like `wparam`, `swtmp`, `DWP`.
- **Integration role:** Emits one callable assembly routine, performing 16 DES rounds in pairs and repeating an outer loop (`25` counter on stack), then final permutation and output writeback.
- **Risks:** Extremely architecture-specific and hard to validate; table-driven S-box lookups are data-dependent memory access (side-channel concern on modern threat models); legacy DES path is cryptographically obsolete for new designs.
- **Study notes:** Compare `D_ENCRYPT` flow and parameter usage with `des-586.pl` to understand schedule/salt handling differences; verify where caller provides pre/post permutation state and how the `25`-iteration loop is consumed.

## FILE: `sources/security/openssl/crypto/des/asm/des-586.pl`

- **Purpose:** Main x86 perlasm generator for DES/3DES primitives and CBC wrappers on i586-class targets.
- **Important symbols/config:** Exports `_x86_DES_encrypt`, `_x86_DES_decrypt`, `DES_encrypt1`, `DES_encrypt2`, `DES_encrypt3`, `DES_decrypt3`, `DES_ncbc_encrypt`, `DES_ede3_cbc_encrypt`, `DES_SPtrans`; `-DOPENSSL_SMALL_FOOTPRINT` toggles folded-loop vs unrolled round core.
- **Dependencies:** `x86asm.pl`, `cbc.pl`, `desboth.pl`; uses internal macros/functions `D_ENCRYPT`, `IP_new`, `FP_new`, and embedded SP-trans table.
- **Integration role:** Produces both block-level and mode-level routines; dispatches encrypt/decrypt by flag; handles PIC addressing of `des_sptrans`.
- **Risks:** Highly optimized handwritten assembly has high maintenance burden; dead/odd historical branch in `R_PERM_OP` comment indicates legacy quirks; DES table lookups are not constant-time by modern standards.
- **Study notes:** Track call graph (`DES_encrypt1/2` -> `_x86_DES_{en,de}crypt` -> `D_ENCRYPT`) and confirm which entry points include IP/FP vs “raw round” behavior.

## FILE: `sources/security/openssl/crypto/des/asm/des_enc.m4`

- **Purpose:** M4 macro source that expands into SPARC assembly (`des_enc.S`) implementing DES/3DES and CBC paths with aggressive scheduling.
- **Important symbols/config:** ABI split via `ABI64`, `FRAME`, `BIAS`, `LDPTR/STPTR`; key macros `ip_macro`, `rounds_macro`, `fp_macro`, `fp_ip_macro`, endian load/store helpers, partial-byte load/store helpers.
- **Dependencies:** Requires `m4` expansion; assembled by GCC/Sun CC for SPARC; relies on DES tables `.des_and` and `DES_SPtrans`.
- **Integration role:** Defines exported functions `DES_encrypt1`, `DES_encrypt2`, `DES_encrypt3`, `DES_decrypt3`, `DES_ncbc_encrypt`, `DES_ede3_cbc_encrypt`; includes inlined loop fusion (`fp_ip_macro`) for CBC throughput.
- **Risks:** Macro-heavy control flow is difficult to audit and debug; correctness depends on exact register discipline and alignment assumptions; DES remains legacy crypto.
- **Study notes:** Start from macro contracts (parameter lists in comments), then map each function’s use-site instantiation; verify short-block (`1..7` byte) handling via jump-table helpers.

## FILE: `sources/security/openssl/crypto/des/asm/desboth.pl`

- **Purpose:** Shared perlasm helper implementing `DES_encrypt3`/`DES_decrypt3` style orchestration by chaining `DES_encrypt2` calls.
- **Important symbols/config:** Single subroutine `DES_encrypt3($name,$enc)`; applies `IP_new` once, runs three `DES_encrypt2` passes with key order determined by `$enc`, then `FP_new`.
- **Dependencies:** Expects perlasm environment (`function_begin_B`, stack helpers, `wparam`, register macros) and an existing `DES_encrypt2` symbol.
- **Integration role:** Included by architecture generators (e.g., `des-586.pl`) to avoid duplicating 3DES orchestration logic.
- **Risks:** Relies on implicit calling/stack conventions and side effects across helpers; easy to break if `DES_encrypt2` signature or register expectations change.
- **Study notes:** Validate key-order semantics against EDE encrypt/decrypt expectations and ensure state writeback between chained calls is intentional.

## FILE: `sources/security/openssl/crypto/des/asm/dest4-sparcv9.pl`

- **Purpose:** Perlasm generator for SPARC T4 hardware-assisted DES/3DES CBC routines using SPARC crypto instructions.
- **Important symbols/config:** Emits `des_t4_key_expand`, `des_t4_cbc_encrypt`, `des_t4_cbc_decrypt`, `des_t4_ede3_cbc_encrypt`, `des_t4_ede3_cbc_decrypt`; uses `des_kexpand`, `des_ip`, `des_round`, `des_iip`; includes `__arch64__` scratch-register directives.
- **Dependencies:** `sparcv9_modes.pl` macro/instruction support; SPARC assembler/toolchain; runtime CPU support for T4 DES instructions.
- **Integration role:** Provides high-performance platform-specific backend for DES/3DES CBC, including unaligned input/output handling and ivec update semantics.
- **Risks:** Hardware/ISA-specific path can be brittle across assemblers/CPUs; complex unaligned partial-store logic (`stda` masks, hazard-avoidance loads) is correctness-sensitive; legacy DES algorithm risk remains.
- **Study notes:** Follow one encrypt/decrypt loop end-to-end with aligned vs unaligned branches; inspect key layout assumptions around `+0x80/+0x100` offsets for 3DES phases.

