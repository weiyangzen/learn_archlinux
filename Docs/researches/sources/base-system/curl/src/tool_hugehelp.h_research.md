# Research: sources/base-system/curl/src/tool_hugehelp.h

Source group: `group-001369-df21fc91f8f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/src/tool_getparam.c`
- **Purpose:** Core CLI option parser for curl tool; maps argv tokens to `OperationConfig`/global state, validates combinations, parses values, and returns `ParameterError`.
- **Important symbols/config:** `aliases[]` (long/short option table, must stay alpha-sorted by long name), `getparameter()`, `parse_args()`, `opt_none()/opt_bool()/opt_file()/opt_secs()/opt_unum()/opt_string()`, parsers like `parse_cert_parameter()`, `GetSizeParameter()`, `set_data()`, `url_query()`, `parse_time_cond()`.
- **Dependencies:** Heavy coupling to `tool_cfgable.h` (config structs/global), `tool_libinfo.h` feature flags, `tool_msgs.h` diagnostics, `tool_helpers.h`, `tool_help.h`, `tool_parsecfg.h`, `var.h`, dynbuf/file helpers, libcurl URL/escape/date APIs.
- **Integration role:** Front door from raw CLI to normalized runtime config; enforces feature gating (`feature_http2`, `feature_ssl`, etc.), conflict rules, and option semantics before transfer execution.
- **Risks:** High regression surface; adding/reordering options can break lookup assumptions; many cross-option mutual exclusions; memory ownership is manual (freed/replaced strings, dynbuf pointers); platform branches (`_WIN32`, `UNICODE`) and `--expand` path can introduce subtle bugs.
- **Study notes:** Track option lifecycle end-to-end (`aliases[]` entry → enum in header → `opt_*` case); audit options with `ARG_CLEAR`/secret handling; verify warning-only paths vs hard errors for security-sensitive options.

## FILE: `sources/base-system/curl/src/tool_getparam.h`
- **Purpose:** Public contract for argument parsing subsystem.
- **Important symbols/config:** `cmdline_t` enum (one ID per long option), arg type flags (`ARG_*`, `ARG_TLS`, `ARG_NO`, `ARG_CLEAR`, `ARG_DEPR`), `LongShort`, `ParameterError`, parser APIs (`getparameter`, `parse_args`, option finders), Unicode conversion macros.
- **Dependencies:** Uses types from `tool_setup.h`; shared with help/parse/helper modules.
- **Integration role:** Single source of truth for option IDs and parser error codes across CLI parsing, help lookup, and diagnostics.
- **Risks:** Enum/table drift with `tool_getparam.c` and generated help; changing `ParameterError` semantics impacts user-facing messages.
- **Study notes:** Validate all new options are wired consistently across enum, alias table, help text, and handling switch.

## FILE: `sources/base-system/curl/src/tool_getpass.c`
- **Purpose:** Fallback implementation of `getpass_r()` for platforms lacking a system one.
- **Important symbols/config:** Platform-specific branches for `__VMS`, `_WIN32`, and POSIX tty (`ttyecho()`, `/dev/tty` read path).
- **Dependencies:** `tool_stderr` output stream, low-level terminal APIs (`termios`/`termio`/`_getch`), unistd/open/read.
- **Integration role:** Enables interactive secret input across OSes while minimizing echo leakage.
- **Risks:** Buffer handling/line termination edge cases; terminal state restoration depends on successful control calls; no explicit secure memory wiping.
- **Study notes:** Review call sites for post-use secret clearing and non-interactive fallback behavior.

## FILE: `sources/base-system/curl/src/tool_getpass.h`
- **Purpose:** Header for fallback password input API.
- **Important symbols/config:** Conditional declaration of `getpass_r()` when `HAVE_GETPASS_R` is absent.
- **Dependencies:** `tool_setup.h` types/macros.
- **Integration role:** Compile-time abstraction so callers use one function regardless of platform.
- **Risks:** Name collision assumptions if platform provides non-standard prototype.
- **Study notes:** Check build system defines `HAVE_GETPASS_R` correctly per target.

## FILE: `sources/base-system/curl/src/tool_help.c`
- **Purpose:** Implements `--help`, category help, per-option manual lookup, version/feature/protocol output, and engine listing.
- **Important symbols/config:** `categories[]`, `print_category()`, `tool_help()`, `tool_version_info()`, `tool_list_engines()`, manual scanning helpers under `USE_MANUAL`.
- **Dependencies:** Generated `helptext[]` (from `tool_listhelp.c`), option metadata (`findlongopt/findshortopt`), runtime feature/protocol data (`tool_libinfo`), terminal width API.
- **Integration role:** Human-facing introspection layer linked to parser metadata and libcurl runtime capabilities.
- **Risks:** Help text accuracy depends on generated artifacts and enum/alias alignment; conditional manual support changes behavior; width wrapping logic can truncate awkwardly on narrow terminals.
- **Study notes:** For option help bugs, trace `tool_help()` lookup path + `showhelp()` boundaries.

## FILE: `sources/base-system/curl/src/tool_help.h`
- **Purpose:** Declarations and shared structures for help subsystem.
- **Important symbols/config:** `scan_ctx`, `helpscan` API, `helptxt` struct, category bitmasks (`CURLHELP_*`), `extern helptext[]`.
- **Dependencies:** Included by help implementation and generated help table.
- **Integration role:** Shared schema binding generated option docs to runtime help printer.
- **Risks:** Bitmask/category mismatches if generation pipeline changes.
- **Study notes:** `CURLHELP_ALL` mask should be revisited if category count expands significantly.

## FILE: `sources/base-system/curl/src/tool_helpers.c`
- **Purpose:** Shared small helpers for parser/transfer behavior and message text.
- **Important symbols/config:** `param2text()` (`ParameterError`→message), `SetHTTPrequest()` (single method enforcement), `customrequest_helper()` (`-X` advisory warnings).
- **Dependencies:** `tool_msgs` for warn/note; `HttpReq` enum contract from other headers.
- **Integration role:** Centralizes repeated policy checks and user-facing phrasing.
- **Risks:** `HttpReq` name arrays must stay aligned with enum order; missing `ParameterError` mapping yields generic “unknown error”.
- **Study notes:** Keep these mappings synchronized when adding request modes or parser errors.

## FILE: `sources/base-system/curl/src/tool_helpers.h`
- **Purpose:** Public declarations for helper utilities.
- **Important symbols/config:** Prototypes for `param2text`, `SetHTTPrequest`, `customrequest_helper`.
- **Dependencies:** `tool_setup.h` for shared types.
- **Integration role:** Light utility interface used by parser and operation code.
- **Risks:** Minimal; mostly ABI/compile consistency.
- **Study notes:** None beyond keeping prototypes synchronized.

## FILE: `sources/base-system/curl/src/tool_hugehelp.h`
- **Purpose:** Declares built-in manual entry points when manual support is compiled.
- **Important symbols/config:** `showhelp()` and `hugehelp()` under `USE_MANUAL`.
- **Dependencies:** `tool_setup.h`.
- **Integration role:** Bridge between help UI and embedded manual blob.
- **Risks:** Build-time feature mismatch can produce unavailable help paths.
- **Study notes:** Confirm manual generation/embedding in build system when debugging help output gaps.

## FILE: `sources/base-system/curl/src/tool_ipfs.c`
- **Purpose:** Rewrites `ipfs://` / `ipns://` URLs into gateway-backed HTTP(S) URLs for transfer.
- **Important symbols/config:** `ipfs_gateway()` (env/file-based gateway discovery), `ipfs_url_rewrite()`, `MAX_GATEWAY_URL_LEN` dynbuf limit use.
- **Dependencies:** `OperationConfig` (`ipfs_gateway` override), libcurl URL API (`CURLU` getters/setters), env/filesystem helpers, message API (`helpf`).
- **Integration role:** Protocol adaptation layer enabling IPFS/IPNS use even when libcurl transport is HTTP(S) via gateway.
- **Risks:** Strict malformed-gateway handling; gateway file parsing is first-line only; path composition/encoding correctness is critical; failure modes map to user-facing generic errors.
- **Study notes:** Validate with edge cases: gateway with path prefix, trailing slash variants, empty input path, malformed `--ipfs-gateway`.

## FILE: `sources/base-system/curl/src/tool_ipfs.h`
- **Purpose:** IPFS rewrite API declaration and shared limits.
- **Important symbols/config:** `MAX_GATEWAY_URL_LEN`, `ipfs_url_rewrite()` under `!CURL_DISABLE_IPFS`.
- **Dependencies:** `tool_setup.h`, `OperationConfig` type visibility.
- **Integration role:** Conditional compile boundary for IPFS support in the tool.
- **Risks:** Limit size and compile guards must match implementation.
- **Study notes:** Ensure callers are wrapped consistently when IPFS is disabled.

## FILE: `sources/base-system/curl/src/tool_libinfo.c`
- **Purpose:** Initializes and exposes runtime libcurl capabilities (protocols/features) as global flags/tokens.
- **Important symbols/config:** Globals `curlinfo`, `built_in_protos`, `feature_names`, booleans like `feature_http2`, `feature_ssl`; `get_libcurl_info()`, `proto_token()`.
- **Dependencies:** libcurl `curl_version_info`; compile guards for IPFS extras.
- **Integration role:** Capability oracle used by parser/help to allow/deny options and report version/features.
- **Risks:** Global mutable state; feature-name fallback path depends on bitmask mapping; pointer-token comparisons assume stable protocol string storage from libcurl.
- **Study notes:** Verify behavior against old libcurl ages (`feature_names` absent) and mixed curl/libcurl versions.

## FILE: `sources/base-system/curl/src/tool_libinfo.h`
- **Purpose:** Exposes libcurl runtime info globals and APIs.
- **Important symbols/config:** Extern declarations for protocol tokens, feature booleans, counts, and initialization functions.
- **Dependencies:** `tool_setup.h`.
- **Integration role:** Shared capability interface across parser/help/operate layers.
- **Risks:** Global-state coupling; must initialize before use.
- **Study notes:** Call-order guarantees should be confirmed in startup path (`operate`/global init).

## FILE: `sources/base-system/curl/src/tool_listhelp.c`
- **Purpose:** Generated static table of option help lines and category bitmasks.
- **Important symbols/config:** `helptext[]` entries (`opt`, `desc`, `categories`), generator note (“DO NOT edit manually”).
- **Dependencies:** `tool_help.h` category constants.
- **Integration role:** Data source consumed by `tool_help.c` for all short help/category views.
- **Risks:** Generated artifact drift from actual parser options if generation step skipped or stale.
- **Study notes:** Treat as build output; update via documented generation command, not manual edits.

## FILE: `sources/base-system/curl/src/tool_main.c`
- **Purpose:** Program entrypoint and top-level initialization/teardown around `operate()`.
- **Important symbols/config:** `main`/`wmain`, `main_checkfds()`, optional memory debug init (`CURL_MEMDEBUG`/`CURL_MEMLIMIT`), SIGPIPE ignore, Windows init/special diagnostic (`--dump-module-paths`).
- **Dependencies:** global config init/free, platform modules (`tool_doswin`, `tool_vms`), stderr init, libcurl/global runtime.
- **Integration role:** Orchestrates process-level safety and environment setup before any transfers.
- **Risks:** Platform-specific branches are sensitive; fd-repair loop assumptions depend on OS behavior; debug env toggles can alter runtime characteristics.
- **Study notes:** Useful anchor for startup sequencing and where to insert global diagnostics.

## FILE: `sources/base-system/curl/src/tool_main.h`
- **Purpose:** Shared top-level constants.
- **Important symbols/config:** redirect/retry/parallel defaults and maxima (`DEFAULT_MAXREDIRS`, `RETRY_SLEEP_*`, `MAX_PARALLEL*`).
- **Dependencies:** Included by parsing/operation code.
- **Integration role:** Central policy constants for CLI defaults and clamping.
- **Risks:** Changing constants affects behavior across parser/runtime; keep docs/help consistent.
- **Study notes:** Cross-check with option handling in `opt_unum` and retry logic in operate path.

## FILE: `sources/base-system/curl/src/tool_msgs.c`
- **Purpose:** Centralized user messaging (`note`, `warning`, `error`, argument-help errors) with terminal-width wrapping.
- **Important symbols/config:** `voutf()` formatter/wrapper, prefixes (`Warning:`, `Note:`, `curl:`), gating by global flags (`silent`, `showerror`, `tracetype`), `helpf()` hint text.
- **Dependencies:** `tool_cfgable` global state, `tool_stderr`, terminal width provider.
- **Integration role:** Single channel for consistent diagnostics style and suppression policy.
- **Risks:** Wrapping logic assumes non-empty width and non-newline format strings; message visibility depends on global state transitions.
- **Study notes:** For missing diagnostics, inspect `silent/showerror/tracetype` state at call sites.

## FILE: `sources/base-system/curl/src/tool_msgs.h`
- **Purpose:** Public API for diagnostics functions.
- **Important symbols/config:** Variadic prototypes with `CURL_PRINTF` attributes.
- **Dependencies:** `tool_setup.h`, `tool_cfgable.h`.
- **Integration role:** Shared logging interface across the tool codebase.
- **Risks:** Low; compile-time format checking relies on consistent attributes.
- **Study notes:** Keep signatures stable to preserve format-check benefits.

