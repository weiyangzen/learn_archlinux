# Research: sources/security/gnupg/tests/gpgscm/small-integers.h

Source group: `group-026495-065254e09c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/gpgscm/scheme.c`
- **Purpose**: Main TinyScheme 1.41 engine used by GnuPG’s `gpgscm` test runtime. Implements reader, evaluator, printer, allocator/GC, environments, ports, and optional features (history, hooks, math, threaded dispatch).
- **Important symbols/config**
  - Type system and flags: `enum scheme_types`, `T_*` flags (`T_FINALIZE`, `T_IMMUTABLE`, `T_TAGGED`, mark bits).
  - GC controls: `gc_disable/gc_enable/gc_consume`, reservation model, `USE_GC_LOCKING`.
  - Eval VM: `Eval_Cycle`, opcode dispatch via `dispatch_table` from `opdefines.h`, optional `USE_THREADED_CODE`.
  - Object construction: `mk_*` family (`mk_symbol`, `mk_string`, `mk_vector`, `mk_foreign_object`, etc.).
  - Error/source tracking: `SHOW_ERROR_LINE`, tagging expressions with `(filename . line)`.
  - Optional behavior gates: `USE_HISTORY`, `USE_COMPILE_HOOK`, `USE_ERROR_HOOK`, `USE_SMALL_INTEGERS`, `USE_PLIST`, `USE_MATH`, etc.
- **Dependencies**
  - Internal: `scheme-private.h`, `scheme.h` feature macros/types, `small-integers.h`, `opdefines.h`.
  - System libs: stdio/stdlib/string/ctype/time/float/assert; optional `math.h`; optional dynamic loading (`dynload.h`).
- **Integration role**
  - Provides C API used by test harness (`scheme_init*`, `scheme_load_*`, `scheme_call`, `scheme_eval`, foreign registration).
  - Executes `.scm` test libraries/scripts (`tests.scm`, `xml.scm`, `time.scm`, etc.).
- **Risks**
  - Complex manual memory model (cell segments, finalization, vector multi-cell layout) is fragile.
  - Multiple `assert(!"implemented")` paths in `copy_value` for finalized non-string types; misuse could abort.
  - Numeric behavior uses mixed fixnum/double paths and direct `==` for doubles in places.
  - Extensive compile-time feature switches can create hard-to-test config combinations.
- **Study notes**
  - Read in this order: type/flags → allocation+GC → environment lookup/insertion → `Eval_Cycle` control flow.
  - Track `gc_disable` reservation comments/macros (`*_allocates`) when analyzing correctness.
  - For behavior questions, map Scheme primitive name to opcode via `dispatch_table`.

### `sources/security/gnupg/tests/gpgscm/scheme.h`
- **Purpose**: Public API and build-time feature configuration for TinyScheme integration.
- **Important symbols/config**
  - Feature defaults: `USE_MATH`, `USE_HISTORY`, `USE_THREADED_CODE`, `USE_SMALL_INTEGERS`, hooks, ports, tracing, etc.
  - Platform/export controls: `SCHEME_EXPORT`, `_MSC_VER` branches.
  - Core ABI types: `scheme`, `pointer`, `num`, `foreign_func`, `foreign_object_vtable`.
  - API surface: init/deinit, load/eval/call, define, constructors (`mk_*`), and optional `scheme_interface` vtable.
- **Dependencies**
  - `stdio.h`; compile-time macro environment from build system.
- **Integration role**
  - Contract between interpreter core (`scheme.c`) and external users/extensions/tests.
  - Centralizes toggles that materially change runtime behavior and available primitives.
- **Risks**
  - Macro matrix can silently alter semantics/perf across builds.
  - ABI sensitivity around exported symbols and optional `USE_INTERFACE`.
- **Study notes**
  - Treat this file as the authoritative feature map when reading conditional code in `scheme.c`.

### `sources/security/gnupg/tests/gpgscm/small-integers.h`
- **Purpose**: Generated list of `DEFINE_INTEGER(n)` entries used to prebuild static small integer objects.
- **Important symbols/config**
  - Expands into constant cells when `USE_SMALL_INTEGERS` is enabled.
  - Current generated range in file: `0..817`.
- **Dependencies**
  - Included by `scheme.c` inside static `small_integers[]` initializer.
- **Integration role**
  - Reduces heap allocation for frequent small integers/opcodes, improving allocator and GC pressure.
- **Risks**
  - Generated range is fixed at build/source generation time; assumptions about coverage must match runtime usage.
- **Study notes**
  - Behavior fallback is `mk_integer` allocation when value is outside range or feature is disabled.

### `sources/security/gnupg/tests/gpgscm/t-child.c`
- **Purpose**: Minimal helper executable for process/IPC test cases.
- **Important symbols/config**
  - Command-driven behavior via `argv[1]`: return codes, stdout/stderr writes, fixed-size output (`4096`/`8192`), and `cat`.
  - Windows binary mode handling via `setmode(..., O_BINARY)`.
- **Dependencies**
  - Standard C I/O/string/errno; Windows-specific `fcntl.h`/`io.h`.
- **Integration role**
  - Ground-truth child process for `t-child.scm` process-spawn, pipe, and I/O assertions.
- **Risks**
  - Simple loop `while (!feof(stdin))` pattern can be subtle, though acceptable for this test helper.
- **Study notes**
  - Use this file to understand exactly what each test command string should produce.

### `sources/security/gnupg/tests/gpgscm/t-child.scm`
- **Purpose**: Scheme-level sanity tests for low-level process and IPC primitives.
- **Important symbols/config**
  - Uses `call`, `call-with-io`, `process-spawn-fd`, `process-wait`, `pipe`, and transformer helpers (`tr:*`, `pipe:*`).
  - `qualify` appends `EXEEXT` for platform portability.
- **Dependencies**
  - Relies on utilities from `tests.scm` and on `t-child` executable behavior.
- **Integration role**
  - Verifies end-to-end bridge between Scheme runtime and OS process APIs.
- **Risks**
  - IPC tests can be timing/platform sensitive; buffer-size tests (4096/8192) guard regression on pipe handling.
- **Study notes**
  - This is a high-value spec for expected semantics of process primitives in gpgscm.

### `sources/security/gnupg/tests/gpgscm/tests.scm`
- **Purpose**: Shared test framework library (logging, assertions flow helpers, file/temp helpers, process wrappers, pipeline/transformer DSL, test pool, JUnit XML reporting).
- **Important symbols/config**
  - Process helpers: `call`, `call-with-io`, `process-spawn-fd`, `process-wait`.
  - Resource macros: `letfd`, `lettmp`, `with-working-directory`, temporary dir/file lifecycle helpers.
  - Pipeline monads: `pipeM`, `pipe:*`, `tr:*`.
  - Runner model: `test-pool`, `test` object package, parallel/sequential execution, `report.xml` via `xx` XML package.
  - CLI parsing: `flag`.
- **Dependencies**
  - Depends on runtime primitives exposed by gpgscm C layer and XML package (`xx` from `xml.scm`).
- **Integration role**
  - Core orchestration layer used by test scripts across the gpgscm suite.
- **Risks**
  - Heavy macro/package usage and dynamic behavior can be hard to debug.
  - Parallel execution and temp-resource cleanup are failure-prone areas if primitives regress.
- **Study notes**
  - Learn control flow through `test::run-*`, `test-pool::wait`, and `run-tests*`.
  - `pipe:*`/`tr:*` abstractions are central for IPC-heavy tests.

### `sources/security/gnupg/tests/gpgscm/time.scm`
- **Purpose**: Small time utility library for test logic around approximate expiration timing.
- **Important symbols/config**
  - Unit converters: `minutes->seconds`, `hours->seconds`, `days->seconds`, `weeks/months/years->seconds`.
  - Comparison helper: `time-matches?` with slack tolerance.
- **Dependencies**
  - Pure Scheme arithmetic; no external I/O.
- **Integration role**
  - Shared helper for tests needing coarse-grained temporal checks.
- **Risks**
  - Explicitly approximate (`months=30 days`, `years=365 days`); unsuitable for calendar-accurate logic.
- **Study notes**
  - Intent is pragmatic test tolerance, not civil-time correctness.

### `sources/security/gnupg/tests/gpgscm/xml.scm`
- **Purpose**: Tiny XML emitter used by test infrastructure.
- **Important symbols/config**
  - Package `xx` exposes `textnode`, `tag`, `document`.
  - Escaping tables for text and attributes; `escape-string` optimized for TinyScheme performance constraints.
- **Dependencies**
  - String primitives and output ports from gpgscm runtime.
- **Integration role**
  - Produces JUnit-like XML in `tests.scm` (`report.xml` output).
- **Risks**
  - Minimal feature scope (writer-only, no parser, limited document-level attribute handling comment notes ignored attributes).
  - Correct escaping is critical; implementation includes self-check assertions.
- **Study notes**
  - Focus on closure-returning writer functions (`lambda (sink) ...`) as the core design pattern.

