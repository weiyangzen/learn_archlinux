# Research: sources/base-system/procps/local/git-version-gen

Source group: `group-004371-4609e752c445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/local/Makefile.am`
- **Purpose:** Marks local helper headers as `dist_noinst_HEADERS` so they are shipped in tarballs but not installed system-wide.
- **Important symbols/config:** `dist_noinst_HEADERS` list includes portability and utility headers (`c.h`, `nls.h`, `xalloc.h`, etc.).
- **Dependencies:** Automake distribution logic.
- **Integration role:** Defines the “local support layer” API surface available to in-tree tools/libs.
- **Risks:** Generated/aux headers like `capnames.h` are not listed here; packaging depends on separate generation/distribution rules.
- **Study notes:** Treat this as the manifest of shared internal headers for this subtree.

### `sources/base-system/procps/local/c.h`
- **Purpose:** Central portability/runtime utility header (compiler attrs, program name fallback, error API fallback, common typedefs, usage text macros).
- **Important symbols/config:** `__GNUC_PREREQ`, `__ul_alloc_size`, `program_invocation_short_name` fallback path, `error()`/`error_at_line()` emulation, `warn/err` macros, `uf8..sf64`.
- **Dependencies:** `config.h` feature macros (`HAVE_ERR_H`, `HAVE_ERROR_H`, `HAVE_GETEXECNAME`, etc.), libc headers.
- **Integration role:** Foundation header consumed by many local modules for consistent diagnostics and portability behavior.
- **Risks:** Header-level static buffers/functions are per-TU and not thread-safe; fallback `error_at_line()` prints numeric error code, not strerror text.
- **Study notes:** This file is effectively a compatibility shim adapted from util-linux.

### `sources/base-system/procps/local/capnames.h`
- **Purpose:** Auto-generated capability-number-to-name table.
- **Important symbols/config:** `cap_names[]` designated initializers; `CAPABILITY_COUNT`.
- **Dependencies:** None beyond C compiler support for designated initializers.
- **Integration role:** Supports translating Linux capability IDs to readable strings.
- **Risks:** `cap_names` defines entries `[0]..[40]` but `CAPABILITY_COUNT` is `40` (could represent max index, not array length); easy off-by-one misuse.
- **Study notes:** Since auto-generated, edits should happen in generator source, not here.

### `sources/base-system/procps/local/fileutils.c`
- **Purpose:** Stream-closing and multibyte-read helpers with robust error handling.
- **Important symbols/config:** `close_stream`, `close_stdout`, `getmb`; fallback `__fpending` when `<stdio_ext.h>` is absent.
- **Dependencies:** `nls.h` (`_()`), `c.h` (`error()`), libc stdio/wchar APIs.
- **Integration role:** Prevents silent write failures at program exit; provides byte-stream to wide-char read utility.
- **Risks:** Non-portable fallback `__fpending(fp)` accesses libc internals (`_p`, `_bf`); may break on non-BSD-like stdio layouts.
- **Study notes:** `close_stdout()` is intended for `atexit()` registration in callers.

### `sources/base-system/procps/local/fileutils.h`
- **Purpose:** Public declarations for local file utilities.
- **Important symbols/config:** `close_stream`, `close_stdout`, `getmb`.
- **Dependencies:** `<wchar.h>`; relies on prior `FILE` definition from includer context.
- **Integration role:** Small shared API for command-line tools using robust close and multibyte read helpers.
- **Risks:** Does not include `<stdio.h>` despite `FILE*` in signatures; inclusion order can matter.
- **Study notes:** Verify include hygiene in all users.

### `sources/base-system/procps/local/git-version-gen`
- **Purpose:** Derives project version from `.tarball-version` or Git metadata (`git describe`), with optional tag normalization.
- **Important symbols/config:** Input args (`tarball_version_file`, optional `tag_sed_script`), dirty-tree suffix logic, `v` normalization (`v` prefix removal, `-` to `.` conversion).
- **Dependencies:** POSIX shell, `git`, `sed`, `wc`, `tr`.
- **Integration role:** Build-time version source for `configure`/Automake workflows.
- **Risks:** Assumes `git describe` availability/format; dirty detection and legacy describe handling can diverge across Git versions.
- **Study notes:** Script intentionally emits without trailing newline for `m4_esyscmd`.

### `sources/base-system/procps/local/nls.h`
- **Purpose:** NLS abstraction layer (gettext, pluralization, locale/langinfo fallbacks).
- **Important symbols/config:** `ENABLE_NLS`, `_`, `N_`, `P_`, `LOCALEDIR`, fallback `nl_langinfo` enum IDs.
- **Dependencies:** `config.h`, optional `<locale.h>`, `<libintl.h>`, `<langinfo.h>`.
- **Integration role:** Lets commands compile/run with or without full i18n stack.
- **Risks:** Fallback `nl_langinfo` item values are local enum constants, not guaranteed ABI-compatible with platform constants.
- **Study notes:** Good entry point for understanding cross-platform locale behavior in procps-ng.

### `sources/base-system/procps/local/procio.c`
- **Purpose:** `fopencookie`-based I/O wrapper for `/proc`-like files to handle large reads/writes beyond plain stdio behavior.
- **Important symbols/config:** `pcookie_t`, `fprocopen`, `proc_read`, `proc_write`, delimiter parsing in `mode`, chunk-splitting on `EINVAL`.
- **Dependencies:** GNU extension `fopencookie` (`_GNU_SOURCE`), `openat`, `read/write/lseek`, libc memory APIs.
- **Integration role:** Specialized low-level transport used where procfs semantics (short limits, delimiter-based writes) need custom handling.
- **Risks:** Read callback returns `EOF` (`-1`) when exhausted instead of `0` EOF semantics expected by cookie readers; logic assumes re-seek/read retry is valid; delimiter split path is complex and error-prone.
- **Study notes:** Focus review on callback contract correctness and procfs-specific behavior assumptions.

### `sources/base-system/procps/local/procio.h`
- **Purpose:** Declaration for proc-cookie file opener.
- **Important symbols/config:** `FILE *fprocopen(const char *path, const char *mode);`
- **Dependencies:** Requires `FILE` type availability via includer.
- **Integration role:** Public entry point for modules wanting proc-aware stream I/O.
- **Risks:** Minimal header; same include-hygiene concern as `fileutils.h` (`FILE` without `<stdio.h>`).
- **Study notes:** Mode string has custom delimiter semantics implemented in `.c`.

### `sources/base-system/procps/local/rpmatch.h`
- **Purpose:** Compatibility fallback for `rpmatch`.
- **Important symbols/config:** Macro `rpmatch(r)` if `HAVE_RPMATCH` is missing.
- **Dependencies:** `HAVE_RPMATCH` from configure.
- **Integration role:** Keeps yes/no parsing available on libc without `rpmatch`.
- **Risks:** Fallback only checks first char (`Y/y/N/n`), no locale-aware behavior.
- **Study notes:** Good enough for simple prompts; not equivalent to full libc `rpmatch`.

### `sources/base-system/procps/local/signals.c`
- **Purpose:** Bidirectional signal name/number conversion and signal list formatting utilities.
- **Important symbols/config:** `sigtable[]`, `signal_name_to_number`, `signal_number_to_name`, `strtosig`, `skill_sig_option`, `unix_print_signals`, `pretty_print_signals`.
- **Dependencies:** `signal.h`, `c.h` integer typedefs, `xalloc.h`, standard ctype/string/stdlib.
- **Integration role:** Core signal parsing/printing logic used by CLI tools (e.g., kill-like option parsing and listing).
- **Risks:** Global static buffer for returned strings is not thread-safe/reentrant; heavy platform-ifdef table maintenance burden; compile-time warnings/defaults for missing `SIGRT*`/`SIGSYS` may hide platform drift.
- **Study notes:** Table order intentionally biases common canonical names for number->name lookup.

### `sources/base-system/procps/local/signals.h`
- **Purpose:** Public interface for signal conversion/printing helpers.
- **Important symbols/config:** Prototypes for conversion and print functions.
- **Dependencies:** Consumer includes only; no extra headers required here.
- **Integration role:** Shared API boundary between local library code and commands.
- **Risks:** None major in header itself; behavior caveats (thread safety, formatting) live in implementation.
- **Study notes:** `skill_sig_option` mutates `argc/argv` in-place; callers must account for that.

### `sources/base-system/procps/local/strutils.c`
- **Purpose:** String/number conversion helpers and multibyte display-width calculation.
- **Important symbols/config:** `strtol_or_err`, `strtod_or_err`, `strtod_nol_or_err`, `mbswidth`.
- **Dependencies:** `c.h` for `error`, `xalloc.h` for allocation wrappers, wchar/ctype/errno APIs.
- **Integration role:** Centralized “parse-or-die” utilities used by CLI tools for robust argument handling.
- **Risks:** `strtod_nol_or_err` implements custom parser with limited format support (no exponent, no thousands separators); duplicates include directives suggest low cleanup.
- **Study notes:** `mbswidth` handles overflow/EILSEQ explicitly and can optionally return converted wide string to avoid double conversion.

### `sources/base-system/procps/local/strutils.h`
- **Purpose:** Declarations for string utility functions.
- **Important symbols/config:** Exposes conversion helpers plus `mbswidth` and `stablesort`.
- **Dependencies:** Requires `wchar_t`, `size_t` types from includer or transitive includes.
- **Integration role:** Shared header across utilities requiring strict parsing and width calculations.
- **Risks:** Declares `stablesort` not present in provided `strutils.c` chunk; implementation is elsewhere or missing in this subset.
- **Study notes:** Track `stablesort` definition location during full-tree analysis.

### `sources/base-system/procps/local/strverscmp.c`
- **Purpose:** Version-aware string comparator (numeric segments compared numerically).
- **Important symbols/config:** Finite-state comparison logic (`S_N/S_I/S_F/S_Z`, `next_state`, `result_type`), exported `strverscmp`.
- **Dependencies:** `<ctype.h>` only.
- **Integration role:** Utility comparator for natural/version-like ordering (filenames, versions).
- **Risks:** Custom copied implementation must stay behavior-compatible with expected libc/libiberty semantics.
- **Study notes:** Handles special leading-zero rules (“fractional” numeric chunks).

### `sources/base-system/procps/local/tests.h`
- **Purpose:** Tiny inline test-runner scaffold.
- **Important symbols/config:** `TestFunction`, global `char *testname`, inline `run_tests`.
- **Dependencies:** stdio/stdlib.
- **Integration role:** Lightweight shared harness for internal unit-style tests.
- **Risks:** Defines non-`extern` global `testname` in header, causing multiple-definition hazards across multiple translation units.
- **Study notes:** Safer pattern would be `extern` declaration in header + single definition in a `.c`.

### `sources/base-system/procps/local/units.c`
- **Purpose:** Size scaling/formatting helper (raw/human-readable, SI vs IEC-like).
- **Important symbols/config:** `scale_size`, recursive `power`, suffix table `B/K/M/G/T/P`.
- **Dependencies:** stdio.
- **Integration role:** Shared output formatting for memory/swap-like metrics.
- **Risks:** Static output buffer is non-thread-safe; recursion is simple but unnecessary; assumes input `size` is KiB (`bytes = size * 1024`).
- **Study notes:** Human-readable formatting aims for short fixed-width-ish output, not exact precision.

### `sources/base-system/procps/local/units.h`
- **Purpose:** Declaration for size-scaling helper.
- **Important symbols/config:** `scale_size(...)`.
- **Dependencies:** None explicit.
- **Integration role:** Public API for modules needing consistent size text formatting.
- **Risks:** Return value points to static internal buffer (from implementation), so caller must copy if persistence/thread safety is needed.
- **Study notes:** Exponent semantics are implementation-defined (0/default, 1/bytes, >1 scaled).

### `sources/base-system/procps/local/xalloc.h`
- **Purpose:** Fatal-on-OOM allocation wrappers.
- **Important symbols/config:** `xmalloc`, `xrealloc`, `xcalloc`, `xstrdup`, `xstrndup`, `XALLOC_EXIT_CODE`.
- **Dependencies:** `c.h` for `errx` and attribute macros.
- **Integration role:** Enforces consistent memory-allocation failure policy across local code.
- **Risks:** Process exits on allocation failure; unsuitable for libraries needing recoverable errors.
- **Study notes:** Inline wrappers reduce call overhead and centralize allocation diagnostics.

