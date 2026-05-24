# Research: sources/security/openssl/crypto/poly1305/poly1305_base2_44.c

Source group: `group-026902-0e78b792decc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/poly1305/build.info`
- **Purpose:** Build recipe for Poly1305 inside `libcrypto`, selecting C vs arch-specific assembly and generating asm outputs from Perl scripts.
- **Important symbols/config:** `POLY1305ASM` is chosen from `$target{asm_arch}` only when asm is enabled; `POLY1305DEF=POLY1305_ASM` is then applied with `DEFINE[../../libcrypto]`.
- **Dependencies:** OpenSSL unified build system variables (`$disabled{asm}`, `$target{asm_arch}`), per-arch asm sources, and code generators under `asm/*.pl`.
- **Integration role:** Controls whether [`poly1305.c`]( /home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/poly1305/poly1305.c ) compiles with internal C core or with external asm entry points/function dispatch.
- **Risks:** Wrong/missing `asm_arch` mapping can silently fall back to C; generator/source extension mismatches (`.S`/`.s`) and platform assembler quirks can break specific targets; define propagation is broad (`libcrypto`) so mis-defining affects all dependent modules.
- **Study notes:** Read this first when tracing “why did this platform use C/asm?”, then map selected generated objects to the actual asm implementation files.

## `sources/security/openssl/crypto/poly1305/poly1305.c`
- **Purpose:** Main Poly1305 implementation and public state machine (`Init/Update/Final`), with compile-time selection between pure C arithmetic cores and asm-backed cores.
- **Important symbols/config:** `POLY1305_ASM` toggles code path; `poly1305_blocks(..., padbit)` contract is critical (`padbit=0` only for the final padded single block); `CONSTANT_TIME_CARRY` supports branchless carry handling; two C cores exist: 64+128-bit path (`INT64_MAX && INT128_MAX`) and 32-bit limb fallback.
- **Dependencies:** `crypto/poly1305.h` for `POLY1305` layout/function pointers, `OPENSSL_cleanse` from `<openssl/crypto.h>`, libc `memcpy`.
- **Integration role:** Central API layer that buffers partial blocks, enforces padding behavior, routes to selected backend, and zeroizes context after tag emission.
- **Risks:** Backend correctness relies on strict `padbit` calling convention; compile-time integer-type feature detection affects constant-time/perf characteristics; asm interface mismatch (init return semantics + function pointer setup) can cause wrong backend selection.
- **Study notes:** Focus on `Poly1305_Update` buffering logic and final-block handling first; then compare C vs asm dispatch boundary to verify constant-time behavior is preserved end-to-end.

## `sources/security/openssl/crypto/poly1305/poly1305_base2_44.c`
- **Purpose:** Template/reference core for base-2^44 Poly1305 arithmetic, intended to guide assembly implementations.
- **Important symbols/config:** `poly1305_internal` uses 44-bit limbs (`h[3], r[3], s[2]`); `r` key clamping is applied, then split into 44-bit digits; “lazy reduction” is used between block multiplies.
- **Dependencies:** `uint128_t` support and 64-bit arithmetic assumptions; standalone endian helpers `U8TOU64/U64TO8`.
- **Integration role:** Not listed in the provided `build.info`; appears to be a design/prototyping template rather than default linked backend in this configuration.
- **Risks:** Portability depends on compiler support for 128-bit integer type; template status means it may diverge from production paths if not actively synchronized.
- **Study notes:** Useful for understanding limb decomposition/reduction tradeoffs versus the base-2^32/base-2^64 code in [`poly1305.c`]( /home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/poly1305/poly1305.c ).

## `sources/security/openssl/crypto/poly1305/poly1305_ieee754.c`
- **Purpose:** GCC-oriented floating-point Poly1305 template for non-x87 style implementations, using IEEE754 tricks and controlled rounding mode.
- **Important symbols/config:** Compile guard requires GCC; platform-specific FPU control register save/set/restore (`mxcsr/fpscr/fpc/fsr/fcsr`); biased-representation macros (`EXP`, `TWO*`) and split `r/s` tables.
- **Dependencies:** Inline asm per architecture, IEEE754 double semantics, endian/load-store macros, and strict rounding-mode behavior.
- **Integration role:** Template/reference module for asm/FP implementations; also not present in the provided `build.info` source list, so likely not part of default build here.
- **Risks:** Temporarily mutating FP control state is delicate; platform/compiler assumptions are tight (inline asm, aliasing, exact FP behavior); higher maintenance burden than integer paths.
- **Study notes:** Treat as a specialist optimization reference; verify call boundaries and FP environment restoration if adapting to production use.

## `sources/security/openssl/crypto/poly1305/poly1305_ppc.c`
- **Purpose:** PowerPC runtime dispatcher selecting Poly1305 backend variant based on CPU capabilities.
- **Important symbols/config:** `OPENSSL_ppccap_P` feature bits (`PPC_CRYPTO207`, `PPC_FPU`); sets function pointers (`func[0]` blocks, `func[1]` emit) after chosen init routine.
- **Dependencies:** `arch/ppc_arch.h` capability flags, ppc-specific init/blocks/emit symbols supplied by other C/asm objects.
- **Integration role:** Implements the asm-side `poly1305_init(..., func)` contract expected by [`poly1305.c`]( /home/sansha/Github/learn_archlinux/sources/security/openssl/crypto/poly1305/poly1305.c ) when `POLY1305_ASM` is enabled.
- **Risks:** Dispatch correctness depends on capability detection; wrong function-pointer pairing could cause ABI/logic mismatches; 32-bit-only FPU branch (`sizeof(size_t)==4`) is easy to overlook during platform bring-up.
- **Study notes:** When debugging PPC behavior, inspect this dispatch first, then validate that corresponding backend objects are actually built/linked for the detected capability path.

