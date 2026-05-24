# Research: sources/security/openssl/apps/include/__DECC_INCLUDE_PROLOGUE.H

Source group: `group-026800-a75547dec7a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/apps/include/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** VMS/HP C include epilogue that restores compiler symbol-name pragma state after app headers.
- **Important symbols/config:** `#pragma names restore` guarded by `#ifndef __cplusplus`.
- **Dependencies:** Paired with `__DECC_INCLUDE_PROLOGUE.H`; only meaningful on DEC/HP C on VMS.
- **Integration role:** Auto-included after headers in this directory to avoid leaking altered name-handling mode.
- **Risks:** If prologue/epilogue pairing breaks, symbol mangling behavior may leak across headers.
- **Study notes:** Tiny platform shim; behavior is compiler-specific, not OpenSSL runtime logic.

### `sources/security/openssl/apps/include/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** VMS/HP C include prologue that saves and changes symbol naming mode.
- **Important symbols/config:** `#pragma names save`; `#pragma names as_is,shortened` (31-char-limit workaround style).
- **Dependencies:** Restored by epilogue header; disabled for C++ compiler via `#ifndef __cplusplus`.
- **Integration role:** Applied before headers so long symbols are deterministically shortened for VMS toolchains.
- **Risks:** Misuse can cause link/name mismatches on legacy platforms.
- **Study notes:** Platform-compatibility glue for legacy symbol length constraints.

### `sources/security/openssl/apps/include/app_libctx.h`
- **Purpose:** API for OpenSSL app-level `OSSL_LIB_CTX` lifecycle and property query handling.
- **Important symbols/config:** `app_create_libctx`, `app_get0_libctx`, `app_set_propq`, `app_get0_propq`.
- **Dependencies:** `<openssl/types.h>` for `OSSL_LIB_CTX`.
- **Integration role:** Centralizes per-app provider/library context and global property query for fetches.
- **Risks:** Global/shared context implies ordering/thread-safety concerns if used inconsistently.
- **Study notes:** Key entrypoint for provider-era OpenSSL CLI behavior.

### `sources/security/openssl/apps/include/app_params.h`
- **Purpose:** Helpers to introspect/print `OSSL_PARAM` definitions and values.
- **Important symbols/config:** `print_param_types`, `print_param_value`.
- **Dependencies:** `<openssl/core.h>` (`OSSL_PARAM`).
- **Integration role:** Debug/UX support for provider/keymgmt parameter surfaces in apps/tests.
- **Risks:** Mostly output-only; risk is formatting drift vs provider param semantics.
- **Study notes:** Useful for understanding dynamic provider parameter plumbing.

### `sources/security/openssl/apps/include/apps.h`
- **Purpose:** Primary umbrella header for OpenSSL CLI/app support layer; declares broad utility APIs and shared globals.
- **Important symbols/config:** File-format and IO utilities, config/module loading, cert/key/CRL loaders, verification setup, HTTP helpers, DB/CA index APIs, provider helpers, keygen helpers, and many option-processing-adjacent helpers.
- **Dependencies:** Internal headers (`common.h`, `nelem.h`, `apps_ui.h`, `opt.h`, `fmt.h`, `platform.h`, `app_libctx.h`) plus large OpenSSL surface (`BIO`, `X509`, `CONF`, `OCSP`, `HTTP`, etc.).
- **Integration role:** Core contract used by most `apps/` commands; concentrates cross-command behavior.
- **Risks:** Very high coupling/global state (`bio_in/out/err`, config defaults, verification globals) and large API surface increase regression risk.
- **Study notes:** Treat as architectural map of CLI runtime; split mentally into IO/config/security/networking/provider clusters.

### `sources/security/openssl/apps/include/apps_ui.h`
- **Purpose:** Password/UI callback abstractions for app commands.
- **Important symbols/config:** `PW_CB_DATA`, `password_callback`, UI method setup/getters, `PW_MIN_LENGTH`.
- **Dependencies:** `<openssl/ui.h>`, `<openssl/types.h>`, global `bio_err`.
- **Integration role:** Standardizes interactive/non-interactive passphrase prompting across apps.
- **Risks:** UI method lifetime/global override ordering can affect prompts and automation.
- **Study notes:** Companion to password-related APIs declared in `apps.h`.

### `sources/security/openssl/apps/include/cmp_mock_srv.h`
- **Purpose:** Declarations for CMP mock server support (mainly testing/dev tooling).
- **Important symbols/config:** `ossl_cmp_mock_srv_new/free`, request processing, numerous setters controlling returned certs/status/errors/polling.
- **Dependencies:** Gated by `#ifndef OPENSSL_NO_CMP`; depends on `<openssl/cmp.h>`.
- **Integration role:** Enables deterministic CMP server behavior for integration tests and app scenarios.
- **Risks:** Test scaffolding can diverge from production CMP behavior if assumptions age.
- **Study notes:** Rich control surface indicates use for negative/edge-case protocol testing.

### `sources/security/openssl/apps/include/configuration.h.in`
- **Purpose:** Template-generated app configuration header with arrays of disabled protocols/algorithms/features.
- **Important symbols/config:** Perl template emits `static const char * const openssl_disabled_*[]`.
- **Dependencies:** Build-time config data (`%config`), template engine, generated header consumer code.
- **Integration role:** Bridges configure-time feature disables into runtime-readable app metadata.
- **Risks:** Build-system/template mismatch can produce stale or incomplete disable lists.
- **Study notes:** Not handwritten C logic; review generated output in build tree when debugging.

### `sources/security/openssl/apps/include/ec_common.h`
- **Purpose:** Shared EC option string tables for apps.
- **Important symbols/config:** `point_format_options[]`, `asn1_encoding_options[]`.
- **Dependencies:** Enabled only when `!OPENSSL_NO_EC`.
- **Integration role:** Canonical CLI option value sets for EC point format/encoding modes.
- **Risks:** `static` arrays in header duplicate per translation unit (acceptable but intentional).
- **Study notes:** Lightweight constants header, no functions.

### `sources/security/openssl/apps/include/fmt.h`
- **Purpose:** Shared file-format constants across apps and tests.
- **Important symbols/config:** `FORMAT_*` enums/bit flags, `B_FORMAT_TEXT`, `FMT_istext`.
- **Dependencies:** Consumer code in apps/test option parsers.
- **Integration role:** Normalizes “intent” of input/output format handling (PEM/DER/SMIME/etc.).
- **Risks:** Numeric constant compatibility matters across parsing/IO paths.
- **Study notes:** Fundamental vocabulary for `opt_format` and BIO open helpers.

### `sources/security/openssl/apps/include/function.h`
- **Purpose:** Command-function registry metadata types for app dispatch/help.
- **Important symbols/config:** `FUNC_TYPE`, `FUNCTION`, `DEFINE_LHASH_OF_EX(FUNCTION)`, `DISPLAY_COLUMNS`, `calculate_columns`.
- **Dependencies:** `<openssl/lhash.h>`, `opt.h` (`OPTIONS`).
- **Integration role:** Powers command cataloging, categorization, and help formatting.
- **Risks:** Deprecation metadata fields must stay consistent with command behavior/docs.
- **Study notes:** Central for command-table-driven CLI architecture.

### `sources/security/openssl/apps/include/http_server.h`
- **Purpose:** Minimal HTTP server interface for ASN.1 request/response handling in apps.
- **Important symbols/config:** `http_server_init`, `http_server_get_asn1_req`, `http_server_send_asn1_resp`, `http_server_send_status`; `HAVE_FORK`/`HTTP_DAEMON` conditionals.
- **Dependencies:** `apps.h`, `log.h`, socket/posix/fork availability.
- **Integration role:** Supports responder-style tools (e.g., OCSP/CMP-related server modes) with optional multi-process daemon mode.
- **Risks:** Platform-conditional behavior, daemon/fork complexity, and network error handling surfaces.
- **Study notes:** API comments are detailed and define ownership/lifecycle contracts clearly.

### `sources/security/openssl/apps/include/log.h`
- **Purpose:** Logging and verbosity abstraction for apps, including syslog fallback behavior.
- **Important symbols/config:** `LOG_*` mappings, `LOG_TRACE`, `log_set_verbosity`, `trace_log_message`.
- **Dependencies:** `<openssl/bio.h>`, optional `<syslog.h>`, platform/socket macros.
- **Integration role:** Unified diagnostic routing to `bio_err` or syslog depending on runtime mode.
- **Risks:** Dual-output constraints and verbosity thresholds can hide needed diagnostics.
- **Study notes:** Designed to mesh with OpenSSL trace categories plus app severity levels.

### `sources/security/openssl/apps/include/names.h`
- **Purpose:** Utility declarations for collecting/sorting/printing algorithm names.
- **Important symbols/config:** `name_cmp`, `collect_names`, `print_names`.
- **Dependencies:** `EVP`, `safestack`, `types`.
- **Integration role:** Used by listing/introspection commands for provider/algorithm name output.
- **Risks:** Mostly presentation; correctness depends on consistent comparator and stack handling.
- **Study notes:** Small but common helper for “list” style CLI output.

### `sources/security/openssl/apps/include/opt.h`
- **Purpose:** Core option parsing framework and shared option macro sets used across OpenSSL apps.
- **Important symbols/config:** Large macro blocks (`OPT_V_*`, `OPT_X_*`, `OPT_S_*`, `OPT_R_*`, `OPT_PROV_*`), `OPTIONS` schema, `opt_*` parsing/query functions.
- **Dependencies:** OpenSSL types/EVP/X509 verify params; formatting flags aligned with `fmt.h`; coordination note with `ssl_conf.c`.
- **Integration role:** Defines both option metadata DSL and runtime parser APIs; central to all command CLIs.
- **Risks:** Macro-heavy design can be brittle; enum/value collisions and help/behavior drift are common maintenance hazards.
- **Study notes:** Critical file for understanding command-line behavior; read with one concrete app command for context.

### `sources/security/openssl/apps/include/platform.h`
- **Purpose:** Platform-specific argv normalization hooks.
- **Important symbols/config:** `copy_argv` for VMS/DECC; `win32_utf8argv` for Windows UTF-8 argv conversion.
- **Dependencies:** `<openssl/e_os2.h>` platform macros.
- **Integration role:** Ensures consistent argv semantics across non-POSIX environments.
- **Risks:** Incorrect argv normalization can break option parsing subtly.
- **Study notes:** Thin abstraction layer; implementation likely in platform-specific `.c` files.

### `sources/security/openssl/apps/include/s_apps.h`
- **Purpose:** SSL/TLS app helper declarations (server/client scaffolding, callbacks, cert setup, diagnostics).
- **Important symbols/config:** networking defaults (`PORT`, `PROTOCOL`), renegotiation macro, server/client setup APIs, cookie callbacks, SSL summary/debug, SRP structs/APIs.
- **Dependencies:** `<openssl/ssl.h>`, `<openssl/srp.h>`, many OpenSSL SSL_CTX/SSL types.
- **Integration role:** Shared backbone for `s_server`, `s_client`, and related SSL app utilities.
- **Risks:** Security-sensitive toggles/callbacks; protocol-version conditionals and SRP paths can introduce subtle interop/security regressions.
- **Study notes:** High-value header for transport/security behavior in demo and diagnostic tools.

### `sources/security/openssl/apps/include/vms_term_sock.h`
- **Purpose:** VMS terminal-socket compatibility interface constants and function prototype.
- **Important symbols/config:** `TERM_SOCK_CREATE/DELETE`, success/failure codes, `TerminalSocket(...)`.
- **Dependencies:** VMS-specific implementation.
- **Integration role:** Enables socket handling tied to VMS terminal environment in relevant apps.
- **Risks:** Legacy platform-only path; low visibility may hide bit-rot.
- **Study notes:** Isolated compatibility shim, likely unused on mainstream platforms.

