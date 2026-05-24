# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitConfigInternal.h

Source group: `group-014018-9f66211adc6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitConfig.h`

- **Purpose:** Top-level default feature/config switches for SLJIT (stack utility, allocator model, debug/verbose, argument checks, threading assumptions).
- **Important symbols/configuration:** `SLJIT_UTIL_STACK`, `SLJIT_SINGLE_THREADED`, `SLJIT_STD_MACROS_DEFINED`, `SLJIT_EXECUTABLE_ALLOCATOR`, `SLJIT_PROT_EXECUTABLE_ALLOCATOR`, `SLJIT_WX_EXECUTABLE_ALLOCATOR`, `SLJIT_ARGUMENT_CHECKS`, `SLJIT_DEBUG`, `SLJIT_VERBOSE`.
- **Dependencies:** Intended to be overridden by `sljitConfigPre.h` when `SLJIT_HAVE_CONFIG_PRE` is enabled; expects external macros (`SLJIT_MALLOC`, `SLJIT_FREE`, etc.) when standard macros are disabled.
- **Integration role:** Establishes compile-time defaults consumed by later CPU/internal headers and `sljitLir.c`; allocator/security policy here directly affects executable-memory behavior.
- **Risks:** Default `SLJIT_DEBUG=1` and `SLJIT_VERBOSE=1` can be costly/noisy in production if not overridden; executable allocator mode choices trade security/perf/compatibility (notably fork incompatibility warning in PROT allocator comment).
- **Study notes:** Start here to understand “expected host integration contract” before reading internals.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitConfigCPU.h`

- **Purpose:** Architecture selection and auto-detection layer.
- **Important symbols/configuration:** Per-arch defines (`SLJIT_CONFIG_X86_64`, `SLJIT_CONFIG_ARM_64`, etc.), `SLJIT_CONFIG_AUTO`, `SLJIT_CONFIG_UNSUPPORTED`, family aliases (`SLJIT_CONFIG_X86`, `SLJIT_CONFIG_ARM`, ...).
- **Dependencies:** Relies on compiler/OS predefined macros (`__x86_64__`, `__aarch64__`, `_M_X64`, etc.).
- **Integration role:** Resolves exactly one target architecture and disables executable allocator on unsupported targets (`#undef SLJIT_EXECUTABLE_ALLOCATOR`).
- **Risks:** Misconfigured manual defines trigger hard compile errors; auto-detection quality depends on toolchain macro correctness (cross/embedded builds are sensitive).
- **Study notes:** Verify this file’s output first when porting to a new target or debugging wrong backend selection.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitConfigInternal.h`

- **Purpose:** Core portability contract: types, ABI/calling-convention constants, cache flush strategy, register model constants, debug/assert behavior.
- **Important symbols/configuration:** Integer/fp typedefs (`sljit_sw`, `sljit_uw`, etc.), endianness/unaligned flags, `SLJIT_CACHE_FLUSH`, `SLJIT_EXEC_OFFSET`, register-count macros, temp-register macros, `SLJIT_ASSERT`/`SLJIT_UNREACHABLE`, `SLJIT_FALLTHROUGH`.
- **Dependencies:** Standard C runtime (`malloc/free/memcpy/memset`), OS/platform headers for icache flush and executable memory APIs, architecture macros from `sljitConfigCPU.h`.
- **Integration role:** Supplies the canonical compile-time constants and utility macros used by all emitters/backends and allocator code.
- **Risks:** Cache-flush path is platform/compiler-fragile (comments already call out toolchain pitfalls); wrong endianness/word-size assumptions would corrupt codegen semantics; allocator hook mismatches can break JIT memory safety.
- **Study notes:** Treat this as the “ABI truth table” for SLJIT; when behavior differs per CPU, check this file before backend code.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitLir.c`

- **Purpose:** Main architecture-independent LIR implementation and validation layer, plus glue to architecture-specific emitters/allocators.
- **Important symbols/configuration:** Error/check macros (`CHECK_ERROR`, `FAIL_IF`), buffer allocators (`ensure_buf`, `ensure_abuf`), compiler lifecycle (`sljit_create_compiler`, `sljit_free_compiler`), argument validators (`check_sljit_emit_*` family), verbose disassembly/logging helpers, fallback/default implementations (`sljit_emit_cmp`, `sljit_emit_fcmp`, unsupported stubs), backend includes (`sljitNative*.c`), serialization include (`sljitSerialize.c`).
- **Dependencies:** `sljitLir.h`, `sljitUtils.c`, allocator source includes selected by config, native backend source selected by architecture macros, optional Win32 APIs.
- **Integration role:** Central dispatcher between public SLJIT API and per-CPU backend emitters; enforces argument/contracts in debug/check modes; manages internal metadata for labels/jumps/const pools and final executable memory transitions.
- **Risks:**  
  - Concurrency concern: `compiler_initialized` is a plain static flag despite “thread safe initialization” comment (race potential unless backend init is inherently safe).  
  - Heavy macro indirection can hide control flow and make auditing harder.  
  - Feature fallbacks return `SLJIT_ERR_UNSUPPORTED` on many arch combinations; callers must handle capability variance.  
  - Minor logging inconsistency visible: some verbose paths use `printf` instead of `fprintf(compiler->verbose, ...)`.
- **Study notes:** Best reading path is: public API function -> `check_sljit_emit_*` validator -> local offset adjustment helpers -> backend call. This file is the control-plane; backend files are the data-plane/codegen specifics.

