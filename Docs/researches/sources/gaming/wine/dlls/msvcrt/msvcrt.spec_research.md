# Research: sources/gaming/wine/dlls/msvcrt/msvcrt.spec

Source group: `group-019179-4e0abd614ad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvcrt/misc.c`
- **Purpose**: Implements assorted CRT APIs: RNG (`srand/rand/rand_s`), search/sort (`_lfind/_lsearch/bsearch/qsort` and `_s` variants), timing/sleep, output format toggles, stack-overflow recovery, pointer encoding wrappers, byte-swap helpers, and several version-gated CRT glue exports.
- **Important symbols/config**:
  - `output_format` + `_get_output_format/_set_output_format` (`_TWO_DIGIT_EXPONENT` validation).
  - Thread-local RNG seed via `msvcrt_get_thread_data()->random_seed`.
  - Parameter validation via `MSVCRT_CHECK_PMT`.
  - `_MSVCR_VER` gates for API surface compatibility.
  - i386-only `_chkesp` assembly trap and `chkesp_fail`.
- **Dependencies**: Win32/NT APIs (`Beep`, `Sleep`, `VirtualProtect`, `EncodePointer`, `UnhandledExceptionFilter`, etc.), Wine debug macros, CRT internals from `msvcrt.h`.
- **Integration role**: Core “utility” implementation backing many exports listed in `msvcrt.spec`; provides behavior parity for legacy and newer MSVCR/UCRT entry points.
- **Risks**:
  - `rand_s` null-path writes `*pval` in error branch (`if (!pval || !RtlGenRandom(...)) { *_errno()... }`) can dereference null.
  - Custom quicksort behavior intentionally not fully identical to native (comment acknowledges mismatches).
  - `_resetstkoflw` relies on guard-page behavior; subtle platform/runtime differences possible.
- **Study notes**: Good reference for Wine’s compatibility pattern: thin Win32 wrappers + strict PMT checks + version-conditional exports.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/msvcrt.h`
- **Purpose**: Central internal header defining CRT runtime structures, globals, helpers, and internal APIs for the Wine `msvcrt` implementation.
- **Important symbols/config**:
  - `struct __thread_data` (TLS state: errno, RNG seed, strtok buffers, locale/mbcinfo, exception handlers, etc.).
  - `MSVCRT_CHECK_PMT*` macros (invalid parameter behavior + errno setting).
  - Locale/time/multibyte structures (`__lc_time_data`, `threadmbcinfo`) and conversion helpers (`get_aw_cp`, UTF-8/ACP conversion inlines).
  - `_MSVCR_VER`-gated ABI differences (e.g., `FILE` shape for >=140, extra TLS fields, handler APIs).
- **Dependencies**: CRT headers + Win32 headers; ties many internal modules together (locale, IO, heap, exceptions, printf/scanf backends).
- **Integration role**: Contract surface shared across `misc.c`, `process.c`, `scanf/printf` implementations, and startup/teardown modules.
- **Risks**:
  - ABI-sensitive struct layout must stay exact; accidental field drift can break binary compatibility.
  - Heavy version gating increases maintenance complexity.
- **Study notes**: This file is the best map of internal subsystems and lifecycle hooks (`msvcrt_init_*`, `msvcrt_free_*`).

---

### FILE: `sources/gaming/wine/dlls/msvcrt/msvcrt.spec`
- **Purpose**: Export definition file for `msvcrt.dll`; declares symbol names, calling conventions, architecture-specific mappings, aliases, and stubs.
- **Important symbols/config**:
  - `@ cdecl/stdcall/thiscall`, `-arch=...`, `-ret64`, `-norelay`, alias targets (`foo bar`).
  - Large C++ mangled export set (`exception`, `type_info`, operators).
  - Explicit `# stub` entries marking unimplemented exports.
- **Dependencies**: Bound to implementations across all `dlls/msvcrt/*.c`; loader/export machinery depends on exact signatures here.
- **Integration role**: ABI truth source: determines what Windows binaries can link/call and how calls are marshaled per architecture.
- **Risks**:
  - Signature/calling-convention mismatch causes hard runtime breakage (stack corruption esp. i386).
  - Stubs may satisfy linking but fail runtime expectations.
- **Study notes**: Use alongside source to verify coverage and detect missing/partial APIs; especially useful for triaging app compatibility issues.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/mtdll.h`
- **Purpose**: Declares CRT global lock API and lock-index constants used for multi-thread synchronization.
- **Important symbols/config**:
  - `_lock(int)`, `_unlock(int)`.
  - Lock IDs (`_EXIT_LOCK1`, `_POPEN_LOCK`, `_STREAM_LOCKS`, etc.) and `_TOTAL_LOCKS`.
- **Dependencies**: Consumers include modules like `onexit.c` and `process.c`; must align with lock-table implementation elsewhere.
- **Integration role**: Shared synchronization namespace across CRT subsystems.
- **Risks**: Numeric lock IDs are ABI-internal contracts; mismatches with implementation can create deadlocks/data races.
- **Study notes**: Comments mark potentially obsolete locks (“No longer used?”), useful for cleanup audits.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/onexit.c`
- **Purpose**: Implements UCRT-style on-exit table management for compatibility (`_initialize_onexit_table`, `_register_onexit_function`, `_execute_onexit_table`).
- **Important symbols/config**:
  - `_onexit_table_t` fields `_first/_last/_end`.
  - Uses `_EXIT_LOCK1` for thread safety.
  - Dynamic growth strategy: initial 32 entries, doubling with `HeapReAlloc`.
- **Dependencies**: `process.h` types, Win32 heap APIs, `mtdll.h` locking.
- **Integration role**: Supports exit-handler registration/execution expected by modern runtimes and mingw import-lib compatibility.
- **Risks**:
  - Reverse-order execution is correct, but reentrancy/concurrent registration behavior depends on lock scope and table-copy strategy.
  - Allocation failures return `-1`; callers must handle gracefully.
- **Study notes**: Clean example of copy-then-unlock execution to avoid holding global lock while running arbitrary callbacks.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/printf.h`
- **Purpose**: Template-style shared implementation for narrow/wide `printf` family parsing and formatting engine.
- **Important symbols/config**:
  - Compile-time mode switches: `PRINTF_WIDE`, `FUNC_NAME(...)`.
  - Core formatter: `pf_printf`, `pf_integer_conv`, `pf_output_fp`, `pf_output_hex_fp`, special NaN/Inf handlers.
  - Option flags: positional params, legacy wide semantics, legacy msvcrt compatibility, exponent width, standard rounding.
  - Locale-dependent decimal point and multibyte/wide conversion helpers.
- **Dependencies**: `bnum.h` big-number routines for floating formatting precision; locale/errno/internal PMT hooks from `msvcrt.h`; heap APIs.
- **Integration role**: Shared backend for many exported `printf`-style entry points (including UCRT-common wrappers in other files).
- **Risks**:
  - Very complex float formatting/rounding paths; high regression risk vs native corner cases.
  - Mixed legacy vs modern option behavior is subtle and version-dependent.
  - Conversion allocations can fail; error propagation relies on caller handling.
- **Study notes**: Key file for format-compatibility debugging (`%a/%g`, positional args, `%n` policy, legacy flags).

---

### FILE: `sources/gaming/wine/dlls/msvcrt/process.c`
- **Purpose**: Implements spawn/exec/system/popen/dll-load process APIs for ANSI and wide variants.
- **Important symbols/config**:
  - Core launcher: `msvcrt_spawn(flags, exe, cmdline, env, use_path)`.
  - Executable search: `msvcrt_search_executable` with extension probing (`.com/.exe/.bat/.cmd`) and optional `PATH`.
  - Argument/environment marshaling helpers (`msvcrt_argvtos*`, `msvcrt_valisttos*`).
  - `popen` tracking table guarded by `_POPEN_LOCK`.
- **Dependencies**: Win32 process APIs (`CreateProcessW`, `WaitForSingleObject`, etc.), CRT conversion helpers (`wstrdupa_utf8`, codepage helpers), locking from `mtdll.h`.
- **Integration role**: Provides large chunk of process-management exports declared in `msvcrt.spec`; bridges CRT semantics onto Win32 process model.
- **Risks**:
  - Command-line construction explicitly does not handle spaces/quotes like robust Windows escaping (noted in comments).
  - `MAX_PATH` truncation/search behavior can diverge from modern long-path expectations.
  - Global `popen_handles` table lifecycle and handle bookkeeping are concurrency-sensitive.
- **Study notes**: Useful for understanding Wine’s compatibility prioritization: behavior parity over ideal API design.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/scanf.c`
- **Purpose**: Instantiates scanf-family implementations via macro-including `scanf.h` under multiple mode combinations (file/string/console, narrow/wide, secure/non-secure).
- **Important symbols/config**:
  - Local digit helpers `char2digit`, `wchar2digit`.
  - Generated entry points: `vfscanf_l`, `vfwscanf_l`, `vsscanf_l`, secure variants, length-bounded variants, console variants.
  - UCRT bridge exports: `__stdio_common_vsscanf/vswscanf/vfscanf/vfwscanf`.
- **Dependencies**: `scanf.h` template, locale internals, PMT macros, Wine debug.
- **Integration role**: Thin wrapper/orchestration layer around template engine; exposes public ABI and option-routing behavior.
- **Risks**:
  - UCRT option flags are partially recognized; unsupported bits only logged (`FIXME`), not fully emulated.
  - Floating `nan/inf` parsing compatibility explicitly incomplete in comments.
- **Study notes**: Start here for API surface mapping; dive into `scanf.h` for actual parser behavior.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/scanf.h`
- **Purpose**: Macro-driven generic parser core used to generate all scanf variants.
- **Important symbols/config**:
  - Mode macros (`WIDE_SCANF`, `CONSOLE`, `STRING`, `STRING_LEN`, `SECURE`) define I/O primitives, EOF semantics, function signatures.
  - `_FUNCTION_` body implements format parsing, width/prefix handling, integer/float/string/charset conversions.
  - Secure-mode size checks for `%s/%c/%[...]` destinations.
- **Dependencies**: Runtime conversion helpers (`fpnum_parse`, locale), Win32 bitmap APIs (`RTL_BITMAP`) for `%[...]`, file/console primitives, locking macros.
- **Integration role**: Single source of truth for behavior across `scanf`, `sscanf`, `fwscanf`, `_snscanf`, secure forms, etc.
- **Risks**:
  - Macro complexity makes behavior hard to reason about and easy to regress.
  - Some conversions are marked FIXME (wide/char conversion assumptions).
  - Legacy quirks (`%n`, prefix handling, secure truncation behavior) must match native exactly for compatibility.
- **Study notes**: Best read by tracing one instantiation path at a time (e.g., `vsscanf_s_l` then `vfscanf_l`) instead of reading fully macro-expanded mentally.

---

### FILE: `sources/gaming/wine/dlls/msvcrt/sincos.c`
- **Purpose**: Provides `sincos`/`sincosf` symbols for compatibility when GCC fuses adjacent `sin`+`cos` calls.
- **Important symbols/config**:
  - Two simple wrappers: `sincos(double, ...)`, `sincosf(float, ...)`.
  - `#pragma makedep implib` block indicates import-lib compatibility intent.
- **Dependencies**: Standard math functions (`sin/cos/sinf/cosf`).
- **Integration role**: Prevents unresolved symbol failures for binaries expecting GNU-style `sincos*`, even though native msvcrt does not export them.
- **Risks**: Minimal; correctness tied to underlying libm calls.
- **Study notes**: Small but high practical compatibility value for cross-toolchain binaries.

