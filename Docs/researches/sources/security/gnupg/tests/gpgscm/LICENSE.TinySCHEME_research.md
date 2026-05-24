# Research: sources/security/gnupg/tests/gpgscm/LICENSE.TinySCHEME

Source group: `group-026494-216aeae3655d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/gpgscm/LICENSE.TinySCHEME`
- **Purpose:** BSD-style license text for embedded TinyScheme components.
- **Important terms:** Permissive redistribution (source/binary, with/without modification), attribution retention, no-endorsement clause, broad warranty/liability disclaimer.
- **Dependencies/Integration:** Legal dependency for distributing TinyScheme-derived code in `gpgscm`.
- **Risks:** License-compliance risk if notices are omitted from source/binary distributions.

### `sources/security/gnupg/tests/gpgscm/Makefile.am`
- **Purpose:** Automake build/test definition for `gpgscm` and helper `t-child`.
- **Important symbols/config:** `EXTRA_DIST`, `bin_PROGRAMS=gpgscm`, `noinst_PROGRAMS=t-child`, `gpgscm_SOURCES`, `gpgscm_CFLAGS=-imacros scheme-config.h`, `check-local`.
- **Dependencies:** GnuPG common libs (`libcommon`, `libcommonpth`), `libgcrypt`, `libgpg-error`, optional readline/iconv/intl/network libs.
- **Integration role:** Ensures Scheme runtime/test scripts are shipped and local check runs `t-child.scm` through built `gpgscm`.
- **Risks:** Build-order coupling (`$(PROGRAMS): $(common_libs)`) and portability/link failures if optional libs/config macros differ across platforms.

### `sources/security/gnupg/tests/gpgscm/Manual.txt`
- **Purpose:** Upstream TinyScheme 1.41 feature/programmer manual bundled for reference.
- **Important symbols/config:** Documents runtime forms (`gc`, `quit`, `load-extension`, `*error-hook*`, `*sharp-hook*`, `*colon-hook*`, etc.), embedding API (`scheme_init*`, `scheme_load_*`, `assign_foreign`).
- **Dependencies:** Conceptual dependency for maintainers understanding interpreter semantics.
- **Integration role:** Background for why GnuPG adds init/library layers and FFI wrappers.
- **Risks:** Known memory-exhaustion misbehavior and missing Scheme features (no hygienic macros, no `dynamic-wind` in core, etc.) affect test-script expectations.

### `sources/security/gnupg/tests/gpgscm/ffi-private.h`
- **Purpose:** Internal FFI helper macros/types for implementing C-to-Scheme bridge functions.
- **Important symbols/config:** `FFI_ARG_OR_RETURN`, `FFI_RETURN_*`, type conversion predicates (`IS_A_*`, `CONVERSION_*`), function/constant registration macros (`ffi_define_function`, `ffi_define_constant`).
- **Dependencies:** TinyScheme internals (`scheme.h`, `scheme-private.h`) and `gpg-error`.
- **Integration role:** Standardizes calling convention: C handlers return `(err . maybe-value)` or error string for Scheme-side `ffi-apply`.
- **Risks:** Heavy macro indirection can hide type/ownership mistakes; returned error strings are protocol-significant.

### `sources/security/gnupg/tests/gpgscm/ffi.c`
- **Purpose:** Main native FFI implementation exposing OS/process/IO/helpers to Scheme tests.
- **Important symbols/config:** `ffi_init`, `ffi_list2argv`, `ffi_schemify_name`, many `do_*` handlers (`open`, `process_spawn_io`, `file_equal`, `string_index`, etc.), foreign object vtables for estream/process handles.
- **Dependencies:** GnuPG utility/process/sysutils layers, POSIX/Win32 APIs, optional readline, TinyScheme VM API.
- **Integration role:** Core capability layer enabling test scripts to manipulate files/env/processes and assert outputs.
- **Risks:**  
  - `proc_object_finalize` appears logically inverted (`if (!box->proc) gpgrt_process_release(...)`) and may leak live handles or release null.  
  - `do_es_write` uses `strlen` and cannot write Scheme strings containing `\0` (noted in comment).  
  - Complex cross-platform spawn/pipe code is failure-prone under edge I/O conditions.

### `sources/security/gnupg/tests/gpgscm/ffi.h`
- **Purpose:** Public FFI init declaration used by `main.c`.
- **Important symbols/config:** `gpg_error_t ffi_init(...)`.
- **Dependencies:** `gpg-error`, `scheme.h`.
- **Integration role:** Contract boundary between interpreter startup and FFI registration.
- **Risks:** Minimal; API is narrow and central.

### `sources/security/gnupg/tests/gpgscm/ffi.scm`
- **Purpose:** Scheme-side FFI adapter enforcing error protocol and raising Scheme exceptions.
- **Important symbols/config:** `ffi-apply`, `ffi-fail`, documentation macro `ffi-define`, pseudo defs (`_exit`, `get-time`).
- **Dependencies:** Native wrappers from `ffi.c` and exception machinery from `init.scm`.
- **Integration role:** Converts C return convention into idiomatic throw-on-error behavior for all exposed foreign calls.
- **Risks:** All FFI function correctness depends on strict `(err . value)` convention; malformed returns become runtime exceptions.

### `sources/security/gnupg/tests/gpgscm/gnupg.scm`
- **Purpose:** GnuPG-specific environment helpers for test isolation around `GNUPGHOME`.
- **Important symbols/config:** Macros `with-home-directory`, `with-ephemeral-home-directory`.
- **Dependencies:** `setenv/getenv`, `mkdtemp`, `unlink-recursively`, `dynamic-wind`, `finally`, `with-working-directory`.
- **Integration role:** Provides deterministic temporary home directory lifecycle for crypto-tool tests.
- **Risks:** Cleanup/setup functions run via delayed promises; failures in teardown paths can leave temporary state.

### `sources/security/gnupg/tests/gpgscm/init.scm`
- **Purpose:** Large TinyScheme runtime bootstrap: core utilities, macros, control features, exceptions, I/O wrappers.
- **Important symbols/config:** `define-macro`, quasiquote macro, custom `dynamic-wind`/`call/cc` wiring, exception stack (`throw`, `catch`, `finally`, `*error-hook*`), exit/atexit protocol, package/colon hook, `cond-expand`.
- **Dependencies:** TinyScheme primitives plus optional VM features (`*vm-history*`, tagging, etc.).
- **Integration role:** Foundational standard library and control-flow semantics loaded before all higher modules.
- **Risks:** Rebinding control primitives is subtle; bugs here affect all scripts and error behavior globally.

### `sources/security/gnupg/tests/gpgscm/lib.scm`
- **Purpose:** Additional utility library used heavily by tests (assertions, string/list helpers, file/FD helpers).
- **Important symbols/config:** `assert`, `string-split*`, trimming/prefix/suffix checks, `read-line/read-all`, binary file helpers, FFI declarations (`seek`, `random`, `splice`, etc.).
- **Dependencies:** `ffi.scm` interface and functions registered in `ffi.c`.
- **Integration role:** Practical high-level APIs used by test suites and support scripts.
- **Risks:** Some helpers assume mutable list ops like `reverse!`; behavior may depend on list mutability and input shape.

### `sources/security/gnupg/tests/gpgscm/main.c`
- **Purpose:** `gpgscm` executable entrypoint; initializes GnuPG subsystems + TinyScheme and loads runtime scripts.
- **Important symbols/config:** `verbose`, argument parsing (`--verbose`), `GPGSCM_PATH` parsing, `load()` (with optional `mmap`), ordered bootstrap (`init.scm`, `ffi.scm`, `lib.scm`, `repl.scm`, `xml.scm`, `tests.scm`, `gnupg.scm`).
- **Dependencies:** TinyScheme engine, GnuPG common init/logging/i18n utilities, libgcrypt/version checks.
- **Integration role:** Orchestrator that turns TinyScheme into a GnuPG-focused test driver and REPL.
- **Risks:** Startup fails hard if any bootstrap file missing/mislocated; path lookup behavior depends on environment and absolute/relative paths.

### `sources/security/gnupg/tests/gpgscm/makefile.scm`
- **Purpose:** Scheme parser utilities for extracting variable values from Makefiles, including continuation lines and recursive expansion.
- **Important symbols/config:** `parse-makefile`, `parse-makefile-expand`, variable detection via `"$(...)"`.
- **Dependencies:** String/token helpers from `lib.scm`.
- **Integration role:** Supports tests/build tooling that need Makefile metadata from Scheme side.
- **Risks:** Parsing is heuristic, not full GNU make grammar; may mis-handle complex constructs/functions/conditionals.

### `sources/security/gnupg/tests/gpgscm/opdefines.h`
- **Purpose:** Central opcode/primitive definition table for TinyScheme VM build.
- **Important symbols/config:** `_OP_DEF(...)` entries map opcodes, Scheme names, arity bounds, and argument type tests; compile-time gated by `USE_*` flags.
- **Dependencies:** Included by interpreter internals (`scheme-private.h` enum generation and dispatch-related code).
- **Integration role:** Declares language surface available to scripts and to bootstrap libraries.
- **Risks:** Arity/type metadata drift from implementation would cause runtime errors or undefined behavior.

### `sources/security/gnupg/tests/gpgscm/private.h`
- **Purpose:** Tiny private header exporting global verbosity flag.
- **Important symbols/config:** `extern int verbose;`.
- **Dependencies:** Shared by `main.c` and FFI code for diagnostic logging behavior.
- **Integration role:** Minimal cross-module state linkage.
- **Risks:** Global mutable verbosity state can create non-local behavior in logs/tests.

### `sources/security/gnupg/tests/gpgscm/repl.scm`
- **Purpose:** Interactive REPL implementation on top of `prompt` FFI and exception framework.
- **Important symbols/config:** `repl`, `interactive-repl`, `prompt-yes-no?`; handles incomplete expressions via prefix accumulation.
- **Dependencies:** `prompt` from FFI, `catch/throw`, `vm-history-print`.
- **Integration role:** User-facing shell mode when no script is provided.
- **Risks:** Error-path complexity around nested `catch`/`call/cc` can make REPL control flow hard to reason about.

### `sources/security/gnupg/tests/gpgscm/scheme-config.h`
- **Purpose:** Compile-time feature toggles for embedded TinyScheme build variant.
- **Important symbols/config:** `STANDALONE=0`, `USE_MATH=0`, `USE_TRACING=1`, `USE_INTERFACE=1`, `USE_STRING_PORTS=1`, `USE_ERROR_HOOK=1`, `USE_COLON_HOOK=1`, etc.
- **Dependencies:** Consumed by TinyScheme C sources via `-imacros scheme-config.h`.
- **Integration role:** Defines interpreter capability/footprint profile used by GnuPG tests.
- **Risks:** Feature toggles directly alter available primitives and script compatibility.

### `sources/security/gnupg/tests/gpgscm/scheme-private.h`
- **Purpose:** TinyScheme internal structures/API not intended for general public use.
- **Important symbols/config:** `struct scheme`, `struct cell`, `enum scheme_port_kind`, optional `history` structure, opcode enum generation from `opdefines.h`, low-level predicates/accessors.
- **Dependencies:** `scheme.h`, compile-time flags (`USE_HISTORY`, `SHOW_ERROR_LINE`, etc.).
- **Integration role:** Required by FFI internals and interpreter implementation details.
- **Risks:** Tight coupling to VM internals; changes here can silently break FFI assumptions and memory/object handling.

