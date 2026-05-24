# Research: sources/base-system/curl/src/tool_writeout_json.h

Source group: `group-001370-aec7501b5263`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/src/tool_operate.c`
- **Purpose:** Main execution engine for curl tool operations: parse-ready config execution, transfer object lifecycle, serial/parallel scheduling, retry logic, output/file handling, and final orchestration in `operate()`.
- **Important symbols/config:**
  - Transfer list: global `transfers`, `transfersl`, `add_per_transfer()`, `del_per_transfer()`.
  - Lifecycle: `pre_transfer()`, `post_per_transfer()`, `single_transfer()`, `create_transfer()`.
  - Execution modes: `serial_transfers()`, `parallel_transfers()` (plus debug/libuv path).
  - Retry: `retrycheck()`, `retry_sleep()`, `is_outfile_auto_resumable()`.
  - TLS/CA handling: `set_cert_types()` (PKCS#11 => `ENG`), `cacertpaths()` env probing.
  - Entrypoint: `operate()` loads `.curlrc`, parses args, sets share, runs all operations.
- **Dependencies / integration role:** Central coordinator calling into config parsing, option mapping (`config2setopts`), URL globbing, progress, write-out, xattr, SSL session load/save, directory creation, and platform helpers (Win32/VMS).
- **Risks / edge cases:**
  - Complex retry + resume/truncate paths risk subtle data corruption if invariants drift.
  - Global mutable state (`global`, transfer list, progress flags) increases coupling.
  - Platform branches (`_WIN32`, `__VMS`, debug/libuv) are hard to regression-test uniformly.
  - Error precedence/cleanup ordering is intricate; leaks or double-close regressions are possible.
- **Study notes:** Trace call chain `operate()` -> `run_all_transfers()` -> serial/parallel paths; then focus on retry/output truncation logic and `post_per_transfer()` cleanup ordering.

### `sources/base-system/curl/src/tool_operate.h`
- **Purpose:** Defines `struct per_transfer` and public execution/cleanup interfaces.
- **Important symbols/config:** `per_transfer` tracks curl handle, URL/output/upload state, retry/progress counters, stream structs (`outs`, `heads`, `etag_save`), and parallel flags (`added`, `abort`, `skip`).
- **Dependencies / integration role:** Shared core state between operate, progress, header callbacks, write-out, and cleanup logic.
- **Risks:** Struct is broad and stateful; incorrect flag/state transitions can cause retry/output/progress bugs.
- **Study notes:** Map each bitfield to its writer/reader functions in `tool_operate.c` and callbacks.

### `sources/base-system/curl/src/tool_operhlp.c`
- **Purpose:** Helper utilities for transfer list cleanup and URL/output transformations.
- **Important symbols/config:** `clean_getout()`, `output_expected()`, `stdin_upload()`, `urlerr_cvt()`, `add_file_name_to_url()`, `get_url_file_name()`.
- **Dependencies / integration role:** Used by transfer setup to derive upload/download filenames and translate CURLU errors to tool-level CURLcode.
- **Risks:** URL/path parsing and filename sanitization (especially platform-specific) can break output naming or uploads.
- **Study notes:** Pay attention to query-presence behavior in `add_file_name_to_url()` and fallback filename logic in `get_url_file_name()`.

### `sources/base-system/curl/src/tool_operhlp.h`
- **Purpose:** Declarations for operation helper functions.
- **Important symbols/config:** Exposes cleanup, upload/output detection, URL/file conversion helpers.
- **Dependencies / integration role:** Imported by operation setup code and related modules.
- **Risks:** Interface is small; risk is mainly mismatch between declaration and behavior.
- **Study notes:** Keep this aligned with helper usage in `tool_operate.c`.

### `sources/base-system/curl/src/tool_paramhlp.c`
- **Purpose:** Parameter parsing/conversion toolkit and per-operation argument post-processing.
- **Important symbols/config:**
  - Input readers: `file2string()`, `file2memory_range()`.
  - Numeric parsers: `str2num`, `str2unum`, `str2offset`, `secs2ms`, `oct2nummax`.
  - Protocol set parser: `proto2num()` with allow/deny/set semantics.
  - Auth/header helpers: `checkpasswd()`, `add2list()`, `get_args()`.
- **Dependencies / integration role:** Core support for command-line/config option parsing (`tool_getparam`), protocol capabilities (`tool_libinfo`), and operation normalization.
- **Risks:** Parsing correctness and bounds handling are critical; mistakes can silently alter request semantics.
- **Study notes:** `proto2num()` behavior (`=`, `+`, `-`, `all`) and sorting for deterministic output are key.

### `sources/base-system/curl/src/tool_paramhlp.h`
- **Purpose:** Public declarations/macros for parameter helper routines.
- **Important symbols/config:** `MAX_FILE2MEMORY` platform-sized cap; declarations for parsing/conversion and `get_args()`.
- **Dependencies / integration role:** Shared across parameter parser and operation setup.
- **Risks:** Size limits and parser APIs must stay consistent with implementation assumptions.
- **Study notes:** Confirm all parser return enums are handled by callers.

### `sources/base-system/curl/src/tool_parsecfg.c`
- **Purpose:** Implements `.curlrc`/`--config` file parsing with quoting, comments, recursion controls, and per-line option dispatch.
- **Important symbols/config:** `parseconfig()`, `unslashquote()`, `my_get_line()`, `get_line()`, `CONFIG_MAX_LEVELS` interaction via caller.
- **Dependencies / integration role:** Feeds parsed options into `getparameter()`, can allocate new operation blocks on `PARAM_NEXT_OPERATION`.
- **Risks:** Quoting/whitespace edge cases can misparse options; recursion and stdin config handling are sensitive.
- **Study notes:** Understand separator behavior (`:`/`=` only for non-dashed options) and warning paths for unquoted whitespace/single quotes.

### `sources/base-system/curl/src/tool_parsecfg.h`
- **Purpose:** Config parser interface and recursion depth constant.
- **Important symbols/config:** `CONFIG_MAX_LEVELS`, `parseconfig()`, `my_get_line()`.
- **Dependencies / integration role:** Used by main operate flow and SSL session loader.
- **Risks:** Low; mostly API contract surface.
- **Study notes:** Recursion depth policy lives here, enforcement in parser/getparameter flow.

### `sources/base-system/curl/src/tool_progress.c`
- **Purpose:** Transfer progress aggregation/output for parallel and serial runs, plus xfer callback state updates.
- **Important symbols/config:** `xferinfo_cb()`, `progress_meter()`, `progress_finalize()`, helpers `max5data()`, `timebuf()`.
- **Dependencies / integration role:** Consumes `per_transfer` stats and `curl_multi_get_offt()` counters; emits terminal progress line.
- **Risks:** Global static counters can retain state assumptions; percent/speed math must avoid overflow/div-zero.
- **Study notes:** Review how finalized transfers are folded into `all_*already` and how totals are added once via bitflags.

### `sources/base-system/curl/src/tool_progress.h`
- **Purpose:** Progress callback and meter declarations.
- **Important symbols/config:** `xferinfo_cb`, `progress_meter`, `progress_finalize`; unit-test exports.
- **Dependencies / integration role:** Called from operate parallel/serial loops and libcurl callbacks.
- **Risks:** Minimal, primarily API cohesion.
- **Study notes:** Unit-test hooks indicate expected formatting/rounding behavior contract.

### `sources/base-system/curl/src/tool_sdecls.h`
- **Purpose:** Shared tool-side struct/enum declarations for output handling, URL list nodes, tracing modes, HTTP method mode, and filename sanitization status.
- **Important symbols/config:** `OutStruct`, `getout`, `trace`, `HttpReq`, `SANITIZEcode`.
- **Dependencies / integration role:** Foundational schema used across parser, operate, callbacks, write logic.
- **Risks:** High fan-out header; field semantic changes can cascade widely.
- **Study notes:** `OutStruct` ownership/flags (`alloc_filename`, `fopened`, `regular_file`) are central to safe cleanup.

### `sources/base-system/curl/src/tool_setopt.c`
- **Purpose:** Wrapper layer around `curl_easy_setopt` that also emits equivalent C when `--libcurl` is enabled.
- **Important symbols/config:**
  - Enum/bitmask name tables (`setopt_nv_*`).
  - Wrapper funcs: `tool_setopt_enum/bitmask/long/offt/str/ptr/mimepost/slist`.
  - `c_escape()` for generated source string literals.
  - `setopt_bad()` defines “lethal” option failures.
- **Dependencies / integration role:** Used indirectly via macros in `tool_setopt.h`; bridges runtime option setting and codegen (`tool_easysrc`).
- **Risks:** Divergence between option tables and libcurl constants yields inaccurate generated code; escaping limits (`MAX_STRING_LENGTH_OUTPUT`) truncate representation.
- **Study notes:** Distinguish behavior differences when `CURL_DISABLE_LIBCURL_OPTION` is set.

### `sources/base-system/curl/src/tool_setopt.h`
- **Purpose:** Public setopt wrapper API and macros (`my_setopt_*`, `MY_SETOPT_STR`) used by operation option configuration.
- **Important symbols/config:** NameValue structs, mapping macros, compile-time fallback direct-to-libcurl mode.
- **Dependencies / integration role:** Central include for any module setting libcurl options.
- **Risks:** Macro semantics depend on local `config`/`result` variables in some contexts; misuse can introduce hidden coupling.
- **Study notes:** `MY_SETOPT_STR` short-circuit behavior is important in config-to-setopt flows.

### `sources/base-system/curl/src/tool_setup.h`
- **Purpose:** Core tool-wide setup include ordering and platform abstraction glue.
- **Important symbols/config:** Enforces early `curl_setup.h`; declares `tool_stderr`, `toolx_ftruncate` abstraction, platform string-compare macros, optional embedded CA declaration.
- **Dependencies / integration role:** Included by nearly every tool source; provides shared portability surface.
- **Risks:** Header ordering is critical for large-file ABI correctness.
- **Study notes:** File explains why setup include precedence matters before system headers.

### `sources/base-system/curl/src/tool_ssls.c`
- **Purpose:** Load/save libcurl SSL session cache from/to text file (base64-encoded).
- **Important symbols/config:** `tool_ssls_load()`, `tool_ssls_save()`, shared helper `tool_ssls_easy()`, export callback `tool_ssls_exp()`.
- **Dependencies / integration role:** Invoked by operate flow when `global->ssl_sessions` and feature gate allow; uses parser line helper `my_get_line()`.
- **Risks:** Session file parsing robustness and partial import/export failures; warnings are non-fatal in many paths.
- **Study notes:** Format is `base64(shmac):base64(sessiondata)` with comment header on export.

### `sources/base-system/curl/src/tool_ssls.h`
- **Purpose:** SSL session load/save API declarations.
- **Important symbols/config:** `tool_ssls_load`, `tool_ssls_save`.
- **Dependencies / integration role:** Called from operation orchestration.
- **Risks:** Low; behavior complexity is in `.c`.
- **Study notes:** Feature gating occurs in caller, not this header.

### `sources/base-system/curl/src/tool_stderr.c`
- **Purpose:** Initializes and optionally redirects tool diagnostic stream abstraction.
- **Important symbols/config:** global `FILE *tool_stderr`, `tool_init_stderr()`, `tool_set_stderr_file()`.
- **Dependencies / integration role:** `tool_msgs` and other modules write to `tool_stderr`; supports `-` redirect to stdout.
- **Risks:** `freopen` failure can leave stderr unusable; code acknowledges this.
- **Study notes:** Uses precheck open before `freopen` to reduce disruption chance.

### `sources/base-system/curl/src/tool_stderr.h`
- **Purpose:** Stderr utility declarations.
- **Important symbols/config:** init and redirect APIs.
- **Dependencies / integration role:** Used early in startup and messaging paths.
- **Risks:** Minimal.
- **Study notes:** Keeps I/O target abstraction centralized.

### `sources/base-system/curl/src/tool_urlglob.c`
- **Purpose:** Implements curl URL globbing (`{set}`, `[range]`, named globs, output-name substitutions).
- **Important symbols/config:**
  - Parser core: `glob_parse`, `glob_set`, `glob_range`, `peek_ipv6`.
  - Runtime expansion: `glob_next_url`.
  - Output substitution: `glob_match_url` (`#1`, `#<name>`).
  - Error reporting: `globerror`, `glob_show_error`.
- **Dependencies / integration role:** Used by transfer setup for URL expansion and outfile templating.
- **Risks:** Complex parser/state machine; malformed patterns, overflow checks, and IPv6-vs-range disambiguation are tricky.
- **Study notes:** Named glob support and second-glob lookup (`glob2`) are notable for upload/output pairing.

### `sources/base-system/curl/src/tool_urlglob.h`
- **Purpose:** URL glob data structures and API declarations.
- **Important symbols/config:** `URLPattern`, `URLGlob`, `globtype`, `GLOB_PATTERN_NUM`.
- **Dependencies / integration role:** Consumed by operate/setup logic and parser.
- **Risks:** Struct layout tightly coupled with parser/expander internals.
- **Study notes:** `globindex` bridges parsed patterns to `#n` references.

### `sources/base-system/curl/src/tool_util.c`
- **Purpose:** Misc portability helpers for wall-clock retrieval, case-insensitive sorting, truncate wrappers, and Windows executable-path file lookup.
- **Important symbols/config:** `tvrealnow()`, `struplocompare*()`, `toolx_ftruncate_*`, `tool_execpath()` (Win32).
- **Dependencies / integration role:** Used in progress/time logic, protocol sorting, CA bundle and config file lookup on Windows.
- **Risks:** Platform-specific implementations can diverge in behavior/precision.
- **Study notes:** `tool_execpath()` supports `.curlrc` and CA bundle discovery near executable.

### `sources/base-system/curl/src/tool_util.h`
- **Purpose:** Utility helper declarations.
- **Important symbols/config:** timeval provider, string compare helpers, optional Win32 exec-path helper.
- **Dependencies / integration role:** Common low-level support include.
- **Risks:** Low.
- **Study notes:** `struplocompare4sort` exists specifically for `qsort` callbacks.

### `sources/base-system/curl/src/tool_version.h`
- **Purpose:** Tool version identity macros layered on libcurl version macros.
- **Important symbols/config:** `CURL_NAME`, `CURL_VERSION*`, `CURL_ID`.
- **Dependencies / integration role:** Used in version output and identification strings.
- **Risks:** Minimal; macro consistency with libcurl headers required.
- **Study notes:** `CURL_ID` embeds `CURL_OS`.

### `sources/base-system/curl/src/tool_vms.c`
- **Purpose:** VMS-specific shell detection, exit-status handling, and DECC runtime feature initialization.
- **Important symbols/config:** `is_vms_shell()`, `vms_special_exit()`, optional `decc_init()` with `LIB$INITIALIZE`.
- **Dependencies / integration role:** Called in VMS builds to map curl exit behavior for DCL vs POSIX-like shells.
- **Risks:** Highly platform/compiler-version conditional; difficult to validate outside VMS.
- **Study notes:** Exit path deliberately avoids normal `exit()` ambiguity on VMS toolchains.

### `sources/base-system/curl/src/tool_vms.h`
- **Purpose:** VMS-only declarations/macros, including `exit` remap.
- **Important symbols/config:** `vms_show`, `VMSSTS_HIDE`, `exit` macro override to `vms_special_exit`.
- **Dependencies / integration role:** Included where VMS-specific behavior is required.
- **Risks:** Macro override of `exit` is invasive; must stay VMS-guarded.
- **Study notes:** Status encoding macro `VMS_STS` underpins VMS-native exit reporting.

### `sources/base-system/curl/src/tool_writeout.c`
- **Purpose:** Implements `--write-out` variable expansion, formatting, and control directives.
- **Important symbols/config:**
  - Variable map `variables[]` (`writeoutid` + CURLINFO + writer fn).
  - Writers: `writeString`, `writeLong`, `writeOffset`, `writeTime`.
  - Extra directives: `%header{}`, `%time{}`, `%output{}`, `%{json}`, `%{header_json}`.
- **Dependencies / integration role:** Called at end of each transfer in `post_per_transfer()` after final result determination.
- **Risks:** Formatting/parser complexity; invalid variables are runtime warnings; output redirection in write-out can affect stream lifecycle.
- **Study notes:** URL part extraction uses CURLU and supports both input URL and effective URL component families.

### `sources/base-system/curl/src/tool_writeout.h`
- **Purpose:** Declares write-out variable IDs, mapping struct, and `ourWriteOut()`.
- **Important symbols/config:** `writeoutid` enum (includes URL component variables and JSON modes), `writeoutvar`.
- **Dependencies / integration role:** Shared between write-out core and JSON helper.
- **Risks:** Enum ordering/comments imply conventions (e.g., URLE group start marker).
- **Study notes:** Keep variable list synchronized with `variables[]` table in `.c`.

### `sources/base-system/curl/src/tool_writeout_json.c`
- **Purpose:** JSON-specific helpers for write-out data and header serialization.
- **Important symbols/config:** `jsonquoted()`, `jsonWriteString()`, `ourWriteOutJSON()`, `headerJSON()`.
- **Dependencies / integration role:** Used by write-out `%{json}` and `%{header_json}` handlers.
- **Risks:** Output truncation/memory limits (`MAX_JSON_STRING`); header iteration semantics depend on libcurl header API behavior.
- **Study notes:** `headerJSON()` lowercases header keys and aggregates duplicate headers into arrays.

### `sources/base-system/curl/src/tool_writeout_json.h`
- **Purpose:** JSON write-out helper declarations.
- **Important symbols/config:** APIs for quoting, JSON output, and header JSON rendering.
- **Dependencies / integration role:** Included by write-out core.
- **Risks:** Low; implementation complexity is in `.c`.
- **Study notes:** Interface keeps JSON formatting concerns separated from generic write-out parser.

### `sources/base-system/curl/src/tool_xattr.c`
- **Purpose:** Writes selected transfer metadata as filesystem extended attributes (when supported).
- **Important symbols/config:** `fwrite_xattr()`, mapping table (`CURLINFO_REFERER`, `CURLINFO_CONTENT_TYPE`), `stripcredentials()` helper.
- **Dependencies / integration role:** Called in post-transfer output handling when `--xattr` is enabled and output is a file.
- **Risks:** Platform API variation (`fsetxattr` signatures / FreeBSD extattr); metadata write failures are warnings, not fatal.
- **Study notes:** Origin URL xattr intentionally strips user/password before storage.

### `sources/base-system/curl/src/tool_xattr.h`
- **Purpose:** Compile-time feature detection and xattr API declaration/fallback.
- **Important symbols/config:** `USE_XATTR` gates, platform includes, fallback `#define fwrite_xattr(...) 0`.
- **Dependencies / integration role:** Lets callers use a uniform API regardless of platform support.
- **Risks:** Build-time detection correctness is crucial to avoid missing symbol or wrong ABI use.
- **Study notes:** Contains unit-test exposure for `stripcredentials()` when tests are enabled.

