# Research: sources/security/gnutls/src/gnutls-cli-debug-options.json

Source group: `group-026690-32edda8b3abd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/src/certtool.c`
- **Purpose:** Main implementation of `certtool` CLI actions: key/cert/CRL generation, conversion, inspection, verification, PKCS#7/#8/#12 handling.
- **Important symbols/config:** `cmd_parser()`, `common_info_st cinfo`, global format flags (`incert_format`, `outcert_format`), `req_key_type`, `batch`, `ask_pass`, `SET_RSA_PSS_PARAMS`, `SET_RSA_OAEP_PARAMS`.
- **Dependencies:** Heavy GnuTLS X.509/PKCS APIs; local helpers from `certtool-common.h`, `common.h`, option macros from `certtool-options.h`; gnulib `fread_file`, `parse_datetime`.
- **Integration role:** Central dispatcher for almost all certtool subcommands; bridges CLI/template input into GnuTLS object creation/verification and output encoding.
- **Risks:** Very large monolithic command flow; many `app_exit(1)` hard exits; global mutable state; interactive and batch paths mixed; subtle policy defaults (verification profile warning, RSA-PSS parameter requirements) can surprise automation.
- **Study notes:** Trace `cmd_parser()` first, then `generate_certificate()` and `_verify_x509_mem()` for core issuance/validation logic. Pay attention to key usage/extended key usage decisions and CA/EE branching.

## FILE: `sources/security/gnutls/src/cfg.c`
- **Purpose:** Lightweight config parser for name/value options with comments, quoting, and simple escaping.
- **Important symbols/config:** `cfg_load`, `cfg_free`, `cfg_next`; parser helpers `read_name`, `read_value`, `read_quoted_value`; dynamic builders `buffer_append`, `take_option`.
- **Dependencies:** libc stdio/string/ctype; `xsize.h` overflow-safe arithmetic (`xsum`, `xtimes`, `size_overflow_p`).
- **Integration role:** Reusable internal parser likely used by tool config/template consumers (`cfg_init` side).
- **Risks:** Return codes from `buffer_append()` are ignored in callers, so allocation/overflow failures are not handled consistently; `cfg_next()` returns first match only (name suggests iteration but does not provide it).
- **Study notes:** Grammar is permissive (`:`/`=` delimiters optional-ish, quoted/unquoted values). Comments are `#` line comments; trailing colon in names is specially handled.

## FILE: `sources/security/gnutls/src/cfg.h`
- **Purpose:** Public interface for config parser.
- **Important symbols/config:** `struct cfg_option_st { char *name; char *value; }`, `cfg_option_t`, `cfg_load`, `cfg_free`, `cfg_next`.
- **Dependencies:** None beyond C ABI.
- **Integration role:** Contract boundary for modules reading option files.
- **Risks:** `cfg_option_t` typedef is pointer-to-struct, which can obscure ownership/lifetime expectations.
- **Study notes:** Returned list is NULL-terminated by `name == NULL`; callers must always `cfg_free()`.

## FILE: `sources/security/gnutls/src/cli-debug.c`
- **Purpose:** `gnutls-cli-debug` test runner probing server protocol/cipher/feature behavior.
- **Important symbols/config:** `TLS_TEST` table (`tls_tests[]`) drives execution; global creds (`xcred`, `srp_cred`, `anon_cred`); `init_tls_session()`, `cmd_parser()`.
- **Dependencies:** test functions from `tests.h`; socket layer (`socket.h`, `sockets.h`); GnuTLS core and auth credential APIs.
- **Integration role:** Diagnostic client that repeatedly connects, executes targeted checks, and prints human-readable capability/bug indicators.
- **Risks:** Many tests are heuristic and may be sensitive to server policy/rate limits; global state and compile-time feature gating (`ENABLE_SSL3`, `ENABLE_GOST`, etc.) change output surface.
- **Study notes:** Understand semantics via `tls_tests[]` ordering (some tests intentionally disable/alter later behavior). `fatal_failure` entries can short-circuit runs.

## FILE: `sources/security/gnutls/src/cli.c`
- **Purpose:** Main interactive `gnutls-cli` implementation for TLS/DTLS client sessions, verification, STARTTLS, tracing, resumption, and credential modes.
- **Important symbols/config:** Large global option state; `cmd_parser()`, `init_global_tls_stuff()`, `init_tls_session()`, `do_handshake()`, `cert_verify_callback()`, inline command pipeline.
- **Dependencies:** GnuTLS session/cert/PKCS11/DTLS APIs, optional DANE/OCSP/SRTP/ALPN; shared utilities from `common.*`; socket abstraction.
- **Integration role:** User-facing diagnostic/interop client; composes parsing, credential loading, trust setup, handshake control, and I/O relay loop.
- **Risks:** High complexity and many conditional paths; mixed interactive/network loop with inline control commands; security behavior depends heavily on option combinations (`--insecure`, `--tofu`, `--dane`, `--verify-allow-broken`).
- **Study notes:** For behavior tracing: `cmd_parser` → `init_global_tls_stuff` → `socket_open_int` → `do_handshake` → main select loop. Review TOFU/DANE/OCSP flow in `cert_verify_callback`.

## FILE: `sources/security/gnutls/src/common.c`
- **Purpose:** Shared utility layer for CLI tools: printing session/cert info, verification helpers, logging, PIN/password utilities, time override, socket init.
- **Important symbols/config:** `print_info`, `print_cert_info2`, `cert_verify`, `compress_cert_set_methods`, `pin_callback`, `set_system_time`, `simple_ctime`, `log_msg`.
- **Dependencies:** GnuTLS APIs across cert/session/channel binding/PKCS11; platform socket/signal differences.
- **Integration role:** Common runtime services used by `cli`, `cli-debug`, `certtool`, `danetool` and related utilities.
- **Risks:** Static buffers in conversion helpers (`raw_to_string`, `raw_to_hex`, `raw_to_base64`) are non-reentrant/thread-unsafe; `pin_callback` caches PIN globally and is stateful.
- **Study notes:** Important to understand policy surfaces: certificate verification output handling, PIN sourcing order (explicit config/env/prompt), and global time override hook.

## FILE: `sources/security/gnutls/src/common.h`
- **Purpose:** Shared declarations/macros for utility functions and cross-platform transport helpers.
- **Important symbols/config:** `P_PRINT_CERT`, `P_WAIT_FOR_CERT`, `MAX_PIN_LEN`, `is_ip()`, logging/verification/printing APIs, Windows-only transport callbacks.
- **Dependencies:** GnuTLS headers, `certtool-common.h`, socket/system headers.
- **Integration role:** Central header consumed by tool binaries for consistent helper APIs.
- **Risks:** Inline `is_ip()` is heuristic (colon or digit endpoints), not full IP parser; platform-specific compile branches can alter behavior subtly.
- **Study notes:** Time abstraction (`get_system_time`/`set_system_time`) is key for `--attime` deterministic validation.

## FILE: `sources/security/gnutls/src/danetool-options.json`
- **Purpose:** Declarative CLI option spec for `danetool` (metadata, arguments, constraints, conflicts/requires).
- **Important symbols/config:** Tool identity (`name`, usage text); options like `--tlsa-rr`, `--check`, `--host`, `--starttls-proto`, `--local-dns`, `--insecure`, `--check-ee`, `--check-ca`.
- **Dependencies:** Consumed by option-generation tooling (producing `danetool-options.h` style parser artifacts).
- **Integration role:** Source of truth for command-line UX and validation rules.
- **Risks:** Semantic consistency must match `danetool.c`; mismatches between JSON constraints and C logic can create confusing behavior.
- **Study notes:** Good map for available modes and expected arguments before reading implementation.

## FILE: `sources/security/gnutls/src/danetool.c`
- **Purpose:** Implements `danetool` operations to generate TLSA records and verify host TLSA/cert bindings (DANE).
- **Important symbols/config:** `cmd_parser`, `dane_info`, `dane_check`, `obtain_cert`; global `default_dig`, `outfile`.
- **Dependencies:** GnuTLS cert/pubkey APIs; optional `gnutls/dane.h`; shared loader/helpers from `certtool-common.h`, `common.h`, socket layer for live certificate retrieval.
- **Integration role:** Dedicated DANE utility within src tools; can operate from local cert/pubkey or by connecting to host and querying DNSSEC-backed TLSA.
- **Risks:** If compiled without DANE (`HAVE_DANE` off), major functionality disabled; implicit temp-file certificate fetch path introduces I/O/cleanup sensitivity.
- **Study notes:** Verification path combines DNS query parsing plus optional certificate chain check (`dane_verify_crt`) with mode flags (`check-ee`, `check-ca`, `insecure`, `local-dns`).

## FILE: `sources/security/gnutls/src/gen-mech-list.sh`
- **Purpose:** Build-time helper script generating C initializer entries for PKCS#11 mechanism name table.
- **Important symbols/config:** Reads `p11-kit/pkcs11.h` path via `pkg-config`; filters `CKM_` defines; excludes predefined mechanism regex list.
- **Dependencies:** Shell utilities (`pkg-config`, `awk`, `sed`, `grep`, `sort`), p11-kit headers.
- **Integration role:** Code-generation aid for mechanism listings (likely for tools/tests needing symbolic names).
- **Risks:** Fragile parsing via regex/text pipeline; depends on header format and tool availability; exclusion list is manual and can go stale.
- **Study notes:** Output is emitted to stdout as C array entries; no direct file write unless redirected by caller/build system.

## FILE: `sources/security/gnutls/src/gnutls-cli-debug-options.json`
- **Purpose:** Option schema for `gnutls-cli-debug`.
- **Important symbols/config:** Minimal set: `--debug`, `--verbose`, `--port`, `--starttls-proto`, `--attime`.
- **Dependencies:** Option codegen tooling and runtime parser (`gnutls-cli-debug-options.h`).
- **Integration role:** Defines user-visible argument contract for debug client.
- **Risks:** Narrow option surface means behavior tuning mostly happens in code/test table, not via CLI.
- **Study notes:** `reorder-arguments: true` and optional hostname argument align with `cmd_parser` behavior.

## FILE: `sources/security/gnutls/src/gnutls-cli-options.json`
- **Purpose:** Full option schema for `gnutls-cli`.
- **Important symbols/config:** Extensive auth/verification/network/runtime options (`--tofu`, `--strict-tofu`, `--dane`, `--ocsp`, `--priority`, `--resume`, `--starttls-proto`, cert/key/PSK/SRP paths, tracing, inline commands, benchmarks, `--attime`).
- **Dependencies:** Option codegen/parser layer consumed by `cli.c`.
- **Integration role:** Primary declarative interface definition for the interactive client’s large feature set.
- **Risks:** High complexity of option interactions (conflicts/requires/disable-prefix) can cause subtle UX/security outcomes if documentation and implementation diverge.
- **Study notes:** Use this file as canonical map of supported flags before tracing `cmd_parser()` branches in `cli.c`.

