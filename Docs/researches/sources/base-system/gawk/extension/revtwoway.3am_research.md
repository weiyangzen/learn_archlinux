# Research: sources/base-system/gawk/extension/revtwoway.3am

Source group: `group-002130-efecae1cee69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/gawk/extension/filefuncs.3am`
- **Purpose:** Documents `filefuncs` extension APIs: `chdir()`, `stat()`, `fts()`, `statvfs()`.
- **Important symbols/config:** `FTS_*` flags, `ERRNO`, output array schemas (`statdata`, `filedata`, `fsdata`).
- **Dependencies:** System calls/libs `chdir(2)`, `stat(2)`, `lstat(2)`, `fts(3)`, `statvfs(2)`.
- **Integration role:** Contract for AWK-side callers; defines expected array keys and traversal semantics.
- **Risks/notes:** Callers can mutate predefined `FTS_*` vars; doc notes non-identical interface vs native `fts(3)` and calls out questionable `FTS_SKIP` addition.

## FILE: `sources/base-system/gawk/extension/filefuncs.c`
- **Purpose:** Implements AWK extension functions for filesystem/process cwd stats and hierarchy traversal.
- **Important symbols/config:** `do_chdir`, `do_stat`, `do_fts`, `do_statvfs`, `fill_stat_array`, `format_mode`; init exports `FTS_*` variables via `sym_update`.
- **Dependencies:** `gawkapi.h`, local `gawkfts.h` + `stack.h`, POSIX stat/chdir/readlink/fts APIs, optional `statvfs`, heavy portability branches (`__MINGW32__`, `__VMS`).
- **Integration role:** Bridges C file metadata/traversal into AWK associative arrays; `fts()` builds recursive nested array trees.
- **Risks/notes:** Large traversals can consume significant memory (whole tree materialized). Numeric metadata is stored as AWK numbers (precision concerns for very large inode/dev values). `format_mode` uses static buffer (not thread-safe). Windows build hard-disables `fts()`.

## FILE: `sources/base-system/gawk/extension/fnmatch.3am`
- **Purpose:** Documents AWK wrapper over `fnmatch(3)`.
- **Important symbols/config:** `fnmatch(pattern,string,flags)`, `FNM_NOMATCH`, `FNM[...]` flag array.
- **Dependencies:** libc `fnmatch(3)` semantics.
- **Integration role:** Gives AWK scripts portable wildcard matching controls via predefined flag map.
- **Risks/notes:** Users can overwrite `FNM_NOMATCH`; behavior then becomes confusing.

## FILE: `sources/base-system/gawk/extension/fnmatch.c`
- **Purpose:** Implements `fnmatch()` extension and publishes `FNM` constants.
- **Important symbols/config:** `do_fnmatch`, `init_fnmatch`, `flagtable`; `flags_mask` limits accepted bits.
- **Dependencies:** System `<fnmatch.h>` or bundled fallback (`../missing_d/fnmatch.*`); `gawkapi`.
- **Integration role:** Normalizes platform differences and exposes one AWK-callable matcher.
- **Risks/notes:** Unsupported GNU flags degrade to `0` no-op on some systems; masking silently drops unknown flags.

## FILE: `sources/base-system/gawk/extension/fork.3am`
- **Purpose:** Documents simple process-management extension (`fork`, `waitpid`, `wait`).
- **Important symbols/config:** `PROCINFO["pid"]`, `PROCINFO["ppid"]`, `ERRNO`.
- **Dependencies:** `fork(2)`, `wait(2)`, `waitpid(2)`.
- **Integration role:** Minimal process control from AWK.
- **Risks/notes:** Limited API surface (no `exec`, no status decoding).

## FILE: `sources/base-system/gawk/extension/fork.c`
- **Purpose:** Implements `fork()`, `waitpid()`, `wait()` for AWK.
- **Important symbols/config:** `do_fork`, `do_waitpid`, `do_wait`; child-side PROCINFO update via `sym_lookup` + `set_array_element`.
- **Dependencies:** POSIX process APIs, `gawkapi`.
- **Integration role:** Runtime utility extension for scripts coordinating child processes.
- **Risks/notes:** `waitpid` is called with `WNOHANG|WUNTRACED`, so it may return immediately (`0`) instead of blocking; status value is discarded (`NULL` status pointer).

## FILE: `sources/base-system/gawk/extension/fts.3`
- **Purpose:** Upstream BSD/NetBSD manual for the `fts(3)` traversal API.
- **Important symbols/config:** `FTS`, `FTSENT`, `fts_open/read/children/set/close`, full option/flag behavior.
- **Dependencies:** libc `fts` interface assumptions.
- **Integration role:** Reference spec for bundled `gawkfts` implementation and for `filefuncs` traversal mapping.
- **Risks/notes:** Semantics are low-level and path-buffer-lifetime-sensitive; consumers must treat pointers as ephemeral.

## FILE: `sources/base-system/gawk/extension/gawkdirfd.h`
- **Purpose:** Compatibility `dirfd()` shim for systems lacking it.
- **Important symbols/config:** `DIR_TO_FD`, `FAKE_FD_VALUE`, fallback `dirfd(DIR*)`.
- **Dependencies:** `config.h`, `nonposix.h`, `errno`.
- **Integration role:** Shared helper for extension code that needs a directory fd (`gawkfts.c`, `readdir.c`).
- **Risks/notes:** May return fake fd or `ENOTSUP`; callers must handle non-real descriptors.

## FILE: `sources/base-system/gawk/extension/gawkfts.c`
- **Purpose:** Bundled/ported `fts` engine implementation used by gawk extensions.
- **Important symbols/config:** Core walkers `fts_open/read/children/set/close`, helpers `fts_build/stat/safe_changedir/sort/palloc`.
- **Dependencies:** `gawkfts.h`, `gawkdirfd.h`, dirent/stat/chdir/open/fchdir/qsort.
- **Integration role:** Supplies traversal backend when system `fts` cannot be relied on; consumed by `filefuncs.c`.
- **Risks/notes:** Complex state machine; many subtle path/chdir/cycle/error edge cases. Uses mutable shared path buffer and intrusive linked structures, so misuse can corrupt traversal logic.

## FILE: `sources/base-system/gawk/extension/gawkfts.h`
- **Purpose:** Declares `FTS`/`FTSENT` structs, flags, and API prototypes for bundled traversal.
- **Important symbols/config:** `FTS_*` options/info/instructions; macro remapping to `gawk_fts_*`.
- **Dependencies:** `sys/stat` types, platform macro handling (`__THROW`, `MAXPATHLEN` adaptation).
- **Integration role:** ABI contract between `gawkfts.c` and consumers (`filefuncs.c`).
- **Risks/notes:** Structure layout and constants are tightly coupled to implementation; changes are high-risk.

## FILE: `sources/base-system/gawk/extension/inplace.3am`
- **Purpose:** Documents in-place editing extension behavior used via `-i inplace`.
- **Important symbols/config:** `inplace_begin`, `inplace_end`, `inplace::suffix`, `inplace::enable`, fallback `INPLACE_SUFFIX`.
- **Dependencies:** Relies on wrapper AWK script orchestration plus filesystem rename/link semantics.
- **Integration role:** User-facing behavior contract for replacement/backup editing mode.
- **Risks/notes:** Notes ACLs are not preserved; interruptions may leave temp files.

## FILE: `sources/base-system/gawk/extension/inplace.c`
- **Purpose:** Implements redirection-based in-place editing lifecycle.
- **Important symbols/config:** global `state` (`tname`, saved stdout fd/position), `do_inplace_begin`, `do_inplace_end`, `awk_atexit` cleanup.
- **Dependencies:** `stat/chown/chmod/mkstemp/dup2/rename/link`, gawk extension API.
- **Integration role:** Core engine behind `inplace.awk` wrapper.
- **Risks/notes:** Not reentrant (single global state). Fatal-on-error design can abort script abruptly. Backup strategy uses hard link semantics; metadata copy is partial.

## FILE: `sources/base-system/gawk/extension/intdiv.3am`
- **Purpose:** Documents integer division helper returning quotient/remainder together.
- **Important symbols/config:** `intdiv(numerator, denominator, result["quotient"/"remainder"])`.
- **Dependencies:** C-like truncation semantics (`div`-style behavior), optional GMP/MPFR motivation.
- **Integration role:** Avoids intermediate floating-point paths in high-precision use.
- **Risks/notes:** Division by zero is treated as error path.

## FILE: `sources/base-system/gawk/extension/intdiv.c`
- **Purpose:** Implements integer division/mod extension with optional MPFR/GMP-aware path.
- **Important symbols/config:** `double_to_int`, `mpz_conv`, `do_intdiv`, `array_set_number/mpz`.
- **Dependencies:** `gawkapi`; conditional `gmp.h/mpfr.h`.
- **Integration role:** Precision-preserving arithmetic helper for AWK numeric backends.
- **Risks/notes:** Without MPFR support, non-double values are down-converted to IEEE double (precision loss warning only once). Locale/NaN/Inf handling depends on conversion checks.

## FILE: `sources/base-system/gawk/extension/ordchr.3am`
- **Purpose:** Documents character-code conversion helpers `ord()` and `chr()`.
- **Important symbols/config:** `ord(string)` first codepoint; `chr(number)` to string.
- **Dependencies:** Character encoding/runtime locale behavior.
- **Integration role:** AWK convenience functions similar to Pascal style.
- **Risks/notes:** Behavior around invalid sequences is encoding-dependent; wide-char support is versioned note.

## FILE: `sources/base-system/gawk/extension/ordchr.c`
- **Purpose:** Implements `ord`/`chr` with multibyte/wide-char support.
- **Important symbols/config:** `mbrtoc32`/`c32rtomb` (or wchar fallbacks), replacement-char logic (`0xFFFD`), `do_ord`, `do_chr`.
- **Dependencies:** libc multibyte APIs, locale (`nl_langinfo(CODESET)`), `gawkapi`.
- **Integration role:** Encoding bridge between AWK strings and numeric codepoints.
- **Risks/notes:** Byte-mode and multibyte mode differ significantly. Numeric-to-char conversion truncates via unsigned cast; out-of-range inputs can produce empty string or implementation-specific behavior.

## FILE: `sources/base-system/gawk/extension/readdir.3am`
- **Purpose:** Documents directory input parser extension.
- **Important symbols/config:** Record format `inode/name/type`, `PROCINFO["readdir_override"]`.
- **Dependencies:** `opendir/readdir/stat` and filesystem type metadata.
- **Integration role:** Lets AWK treat directories as record streams.
- **Risks/notes:** Field separator expectations (`FS="/"`) unless override mode used.

## FILE: `sources/base-system/gawk/extension/readdir.c`
- **Purpose:** Implements custom input parser for directory reads.
- **Important symbols/config:** parser hooks `dir_can_take_file`, `dir_take_control_of`, `dir_get_record`; `ftype()` mapping; optional field-width override.
- **Dependencies:** `dirent`, `stat`, `gawkapi`, `gawkdirfd.h`; Windows inode fallback using `CreateFile/GetFileInformationByHandle`.
- **Integration role:** Registered input parser that activates for directory paths.
- **Risks/notes:** Type inference may require extra `stat()` calls (cost). Long paths can overflow local `PATH_MAX` buffer in `ftype()` and return `"u"`. Returns slash-delimited synthetic records, so embedded slashes in names are a parsing caveat.

## FILE: `sources/base-system/gawk/extension/readfile.3am`
- **Purpose:** Documents whole-file read function and optional whole-file input parser mode.
- **Important symbols/config:** `readfile(path)`, `PROCINFO["readfile"]`.
- **Dependencies:** Regular-file read semantics and parser registration.
- **Integration role:** Utility for loading complete file contents into AWK.
- **Risks/notes:** Empty-string return is ambiguous without checking `ERRNO`.

## FILE: `sources/base-system/gawk/extension/readfile.c`
- **Purpose:** Implements `readfile()` and parser that yields each file as a single record.
- **Important symbols/config:** `read_file_to_buffer`, `do_readfile`, parser hooks `readfile_can_take_file/readfile_get_record`.
- **Dependencies:** `stat/open/read`, `gawkapi`.
- **Integration role:** Shared backend used by both direct function call and parser mode.
- **Risks/notes:** Requires regular files and pre-sized `st_size`; single `read()` expectation can fail on short reads/interruption. Large files load fully into memory.

## FILE: `sources/base-system/gawk/extension/revoutput.3am`
- **Purpose:** Documents sample output wrapper reversing output strings.
- **Important symbols/config:** `REVOUT` toggle variable.
- **Dependencies:** gawk output-wrapper API.
- **Integration role:** Teaching/example extension, not core functionality.
- **Risks/notes:** Explicitly does not affect default stdout.

## FILE: `sources/base-system/gawk/extension/revoutput.c`
- **Purpose:** Implements output wrapper that reverses bytes written.
- **Important symbols/config:** `rev_fwrite`, `revoutput_can_take_file`, `register_output_wrapper`, auto-init `REVOUT`.
- **Dependencies:** `gawkapi` output wrapper hooks.
- **Integration role:** Example of redirect-output interception path.
- **Risks/notes:** Reversal is per write-buffer, not semantic “line” units. Multibyte encodings will be byte-scrambled.

## FILE: `sources/base-system/gawk/extension/revtwoway.3am`
- **Purpose:** Documents sample two-way processor (`|&`) at pseudo path `/magic/mirror`.
- **Important symbols/config:** Two-way pipeline demo sending text and reading reversed response.
- **Dependencies:** gawk two-way processor extension hooks.
- **Integration role:** Educational companion to `revtwoway.c`.
- **Risks/notes:** Intended as demonstration, not production IPC transport.

## FILE: `sources/base-system/gawk/extension/revtwoway.c`
- **Purpose:** Implements custom two-way processor that stores and returns reversed bytes.
- **Important symbols/config:** `two_way_proc_data_t`, `rev2way_fwrite/get_record`, `revtwoway_can_take_two_way("/magic/mirror")`.
- **Dependencies:** `gawkapi` two-way processor API, descriptor-table sizing.
- **Integration role:** Demonstrates full in/out hook plumbing with shared opaque state.
- **Risks/notes:** Not true streaming process; in-memory buffer model only. Byte-level reverse semantics, limited robustness, and synthetic fd/fp values.

## FILE: `sources/base-system/gawk/extension/rwarray.3am`
- **Purpose:** Documents binary array/state persistence APIs: `writea`, `reada`, `writeall`, `readall`.
- **Important symbols/config:** Multidimensional array support; `SYMTAB` via `writeall/readall`.
- **Dependencies:** Extension-specific binary format and AWK symbol table behavior.
- **Integration role:** Serialization contract for saving/restoring runtime data.
- **Risks/notes:** Traversal order may differ after restore; cross-platform portability is limited (especially numeric formats).

## FILE: `sources/base-system/gawk/extension/rwarray.c`
- **Purpose:** Implements binary serializer/deserializer for arrays and globals.
- **Important symbols/config:** Header `MAGIC="awkrulz\n"`, version `MAJOR=4/MINOR=1`, value type tags (`VT_*`), recursive `write_array/read_array`.
- **Dependencies:** `gawkapi` flatten/set APIs, host/network byte order functions, optional GMP/MPFR I/O.
- **Integration role:** Persistence layer for AWK arrays/SYMTAB with nested structures and typed scalar support.
- **Risks/notes:** Untrusted input can force large allocations. Version mismatch hard-fails. Double values are string-serialized; GMP/MPFR compatibility depends on build/runtime support. `readall` intentionally skips variables already defined.

## FILE: `sources/base-system/gawk/extension/stack.c`
- **Purpose:** Generic pointer stack utility used by extensions.
- **Important symbols/config:** `stack_push/pop/top/empty`, `INITIAL_STACK`, dynamic resize via `realloc`.
- **Dependencies:** libc allocation only.
- **Integration role:** Used by `filefuncs.c` FTS tree builder to track parent arrays.
- **Risks/notes:** Global static singleton state (not thread-safe, no explicit reset/free API).

## FILE: `sources/base-system/gawk/extension/stack.h`
- **Purpose:** Declarations for `stack.c` helper.
- **Important symbols/config:** Function signatures for stack operations.
- **Dependencies:** None beyond C linkage.
- **Integration role:** Minimal interface shared by extension modules.
- **Risks/notes:** K&R-style prototypes (no parameter types for some functions) are legacy-style and less strict.

## FILE: `sources/base-system/gawk/extension/testext.c`
- **Purpose:** Comprehensive extension-API test module (arrays, symbols, scalars, I/O hooks, namespaces, atexit).
- **Important symbols/config:** Large `func_table` of test helpers; embedded AWK test scripts in comments; `init_testext` seeds vars/functions and namespace `test::`.
- **Dependencies:** Broad use of `gawkapi` surface (`sym_lookup/update`, array flattening, scalar cookies, `get_file`, `awk_atexit`, namespace APIs), optional MPFR/GMP.
- **Integration role:** Validation harness for API behavior, not end-user feature module.
- **Risks/notes:** Intentionally mutates globals (`ENVIRON`, variables), prints diagnostics to stdout/stderr, and includes behavior-specific assumptions for test environments.

## FILE: `sources/base-system/gawk/extension/time.3am`
- **Purpose:** Documents time helpers `gettimeofday`, `sleep`, `strptime`.
- **Important symbols/config:** Fractional seconds support, `ERRNO` error signaling, local-time `mktime` conversion behavior.
- **Dependencies:** `gettimeofday/clock_gettime`, `nanosleep/select`, `strptime/mktime`.
- **Integration role:** AWK-accessible wall-clock/time-parse utilities.
- **Risks/notes:** Timezone parsing caveat is called out (timezone in input may not be honored as expected).

## FILE: `sources/base-system/gawk/extension/time.c`
- **Purpose:** Implements time extension with multiple platform fallbacks.
- **Important symbols/config:** `do_gettimeofday`, `do_sleep`, `do_strptime`, Windows precise-time dynamic lookup in `init_time`.
- **Dependencies:** `time.h`, optional `sys/time.h`, `sys/select.h`, Windows FILETIME APIs, bundled `missing_d/strptime.c` fallback.
- **Integration role:** Portable time primitives exposed to AWK runtime.
- **Risks/notes:** `strptime` result is converted through `mktime` (local timezone semantics). Sleep accuracy varies by backend. Some error reporting is mixed (`warning`/`ERRNO` vs direct `fprintf`).

