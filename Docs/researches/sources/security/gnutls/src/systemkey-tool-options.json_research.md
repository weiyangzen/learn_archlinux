# Research: sources/security/gnutls/src/systemkey-tool-options.json

Source group: `group-026691-c0d18ad1af9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/src/gnutls-serv-options.json`
- Purpose: Declarative CLI schema for `gnutls-serv` (test TLS/HTTPS/echo server), likely consumed by AutoOpts-generated parser/help.
- Important options/config: transport/mode (`--udp`, `--http`, `--echo`), cert/key material (`--x509*`, `--rawpk*`), client-auth controls (`--disable-client-cert`, `--require-client-cert`, `--verify-client-cert`), protocol policy (`--priority`, `--alpn*`, `--sni-hostname*`), session behavior (`--noticket`, `--earlydata`, `--maxearlydata`), OCSP stapling (`--ocsp-response`).
- Dependencies: Matches macros used in `serv.c` (`HAVE_OPT`, `OPT_ARG`, `STACKLST_OPT`, etc.).
- Integration role: Source of truth for command surface and validation (ranges, conflicts, deprecations, aliases).
- Risks/study notes: Semantics can drift from implementation (e.g., verify-client-cert behavior/version notes); multi-valued pair options (key/cert, rawpk) require strict ordering and are error-prone.

### `sources/security/gnutls/src/inline_cmds.h`
- Purpose: Defines client-side inline command protocol for `gnutls-cli` interactive stream control.
- Important symbols: `inline_command_t`, `inline_cmds_st`, `inline_commands_def[]`, `MAX_INLINE_COMMAND_BYTES`.
- Dependencies: Used by CLI input-processing code (not shown here); commands are newline-terminated control tokens.
- Integration role: Shared header for command detection/execution pipeline.
- Risks/study notes: Header comment lists only resume/renegotiate, but enum/definitions also include rekey commands (`^rekey1^`, `^rekey^`), so docs and behavior are partially out of sync.

### `sources/security/gnutls/src/ocsptool-common.c`
- Purpose: Shared OCSP request/response helpers (build request, send over HTTP, parse/verify reply).
- Important symbols/config: `host_from_url()`, `_generate_request()`, `send_ocsp_request()`, `check_ocsp_response()`, `OCSP_VALIDITY_SECS`.
- Dependencies: GnuTLS OCSP/X509 APIs, local `socket.*`, `common.h` time helpers.
- Integration role: Core transport/validation logic reused by `ocsptool.c`.
- Risks/study notes: Only plain `http://` handling (no TLS for OCSP transport), simplistic HTTP parsing via `memmem("\r\n\r\n")`, process-terminating `exit(1)` in helper paths reduces composability, and static/global buffers make it non-reentrant.

### `sources/security/gnutls/src/ocsptool-common.h`
- Purpose: Public interface for OCSP helper module.
- Important symbols: action enum (`ACTION_*`), `_generate_request`, `send_ocsp_request`, `check_ocsp_response`, `print_ocsp_verify_res`.
- Dependencies: `gnutls/ocsp.h` types.
- Integration role: Contract layer between `ocsptool.c` and shared OCSP implementation.
- Risks/study notes: Exposes underscored internal-style function (`_generate_request`) as public API; naming suggests “private” but used externally.

### `sources/security/gnutls/src/ocsptool-options.json`
- Purpose: CLI schema for `ocsptool`.
- Important options/config: operational modes (`--request-info`, `--response-info`, `--generate-request`, `--verify-response`, `--ask`), trust/signer sourcing (`--load-trust` vs `--load-signer` conflict), encoding toggles (`--inder`, `--outder`, `--outpem`), nonce toggle (`--[no-]nonce`), relaxed verify (`--ignore-errors`, `--verify-allow-broken`), time override (`--attime`).
- Dependencies: Consumed by generated `ocsptool-options.h` macros in `ocsptool.c`.
- Integration role: Defines valid command combinations and safety-related knobs.
- Risks/study notes: Mode combinations are not fully constrained in schema; some invalid mixes are rejected in C at runtime.

### `sources/security/gnutls/src/ocsptool.c`
- Purpose: Main OCSP CLI orchestration (parse options, load inputs, call common helpers, print/export).
- Important symbols/config: `request_info()`, `response_info()`, `generate_request()`, `verify_response()`, `ask_server()`, `vflags` (`GNUTLS_VERIFY_ALLOW_BROKEN`), `--attime` via `set_system_time`.
- Dependencies: `ocsptool-common.*`, `certtool-common`, GnuTLS OCSP/X509/trust APIs, AutoOpts macros.
- Integration role: User-facing driver for OCSP workflows; bridges files/chains/trust anchors to shared verifier logic.
- Risks/study notes: `init_tls_session()`/`do_handshake()` are stubs (because OCSP HTTP path uses raw socket helper mode); many error paths call `app_exit`, so library-style reuse is limited.

### `sources/security/gnutls/src/p11tool-options.json`
- Purpose: Full CLI schema for PKCS#11 token/object operations.
- Important options/config: token listing/init/PIN ops, object listing/export, keygen (`--generate-privkey`, `--bits|--sec-param|--curve`), write/delete/set-id/set-label, trust markers (`--mark-trusted|--mark-distrusted`), auth flags (`--login`, `--so-login`), batch/noninteractive mode.
- Dependencies: Maps to `p11tool.c` action dispatch and `pkcs11.c` implementations.
- Integration role: Central declarative surface for very broad smartcard/HSM workflows.
- Risks/study notes: Large option matrix with many conflicts/aliases/deprecations increases chance of ambiguous user intent and edge-case behavior.

### `sources/security/gnutls/src/p11tool.c`
- Purpose: `p11tool` front-end parser/dispatcher.
- Important symbols/config: `opt_to_flags()` maps CLI to `GNUTLS_PKCS11_OBJ_FLAG_*`; `cmd_parser()` performs init/provider loading, input format setup, and action routing.
- Dependencies: `p11tool.h` API, `certtool-common` helpers, GnuTLS PKCS#11 init/provider functions.
- Integration role: Glue between option layer and operation implementations in `pkcs11.c`.
- Risks/study notes: Monolithic action chain; error handling is process-exit oriented; correctness depends on consistent flag mapping across many operations.

### `sources/security/gnutls/src/p11tool.h`
- Purpose: Interface and constants for PKCS#11 tool operations.
- Important symbols: function prototypes (`pkcs11_list`, `pkcs11_write`, `pkcs11_generate`, etc.), type constants (`PKCS11_TYPE_*`).
- Dependencies: `common_info_st` from `certtool-common.h`.
- Integration role: Shared boundary between parser (`p11tool.c`) and implementation (`pkcs11.c`).
- Risks/study notes: Type constants are tool-local integers; any drift between caller and callee expectations would silently misroute behavior.

### `sources/security/gnutls/src/pkcs11.c`
- Purpose: Implementation of PKCS#11 operations (list/export/write/generate/delete/token info/mechanisms/random/set metadata).
- Important symbols/config: `FIX/UNFIX` URL resolution macros, `CHECK_LOGIN_FLAG`, `pkcs11_write()` ID-reuse heuristics, `pkcs11_generate()`, `pkcs11_mechanism_list()`.
- Dependencies: GnuTLS PKCS#11/abstract/X509 APIs, p11-kit `CK_MECHANISM_INFO`, `certtool-common` utility loaders and prompts.
- Integration role: Core operational engine used by `p11tool`.
- Risks/study notes: Global `_saved_url` and macro-heavy flow reduce clarity/reentrancy; several paths are exit-on-error; some token flag reporting appears duplicated/mismapped (`*_FINAL_TRY` used where “locked” text is printed), worth focused audit.

### `sources/security/gnutls/src/psk.c`
- Purpose: `psktool` implementation for generating/storing TLS-PSK keys (or dummy binary when PSK disabled).
- Important symbols/config: `MAX_KEY_SIZE`, `write_key()`, username encoding for special chars (hex with `#` prefix), atomic-ish update via temp copy.
- Dependencies: GnuTLS RNG/hex encode, AutoOpts options, POSIX user lookup (non-Windows).
- Integration role: Produces/updates PSK credential file consumed by PSK-enabled TLS endpoints.
- Risks/study notes: Locking via `*.tmp` existence is race-prone; file rewrite strategy is simple but not crash-safe; parsing uses delimiter assumptions and may be brittle with malformed lines.

### `sources/security/gnutls/src/psktool-options.json`
- Purpose: CLI schema for PSK key generation tool.
- Important options/config: `--pskfile`, `--username`, `--keysize` (0..512), debug; deprecated alias `--passwd`.
- Dependencies: Bound to `psk.c` via generated option macros.
- Integration role: Defines minimal user inputs for PSK provisioning.
- Risks/study notes: Option model is straightforward; principal risk is operational (secure file handling), not schema complexity.

### `sources/security/gnutls/src/serv.c`
- Purpose: `gnutls-serv` test server implementing TLS echo/HTTP modes over TCP/DTLS with many feature toggles.
- Important symbols/config: session init (`initialize_session()`), client-cert verify callback, SNI post-client-hello check, ALPN/SRTP/OCSP stapling setup, in-memory session DB (`wrap_db_*`), anti-replay callback, TCP event loop over `listener_item`.
- Dependencies: `gnutls-serv-options` macros, `socket.*`, `udp-serv`, `common` helpers, GnuTLS credential/session APIs, gnulib list utilities.
- Integration role: End-to-end integration test harness for many GnuTLS server-side features and extension paths.
- Risks/study notes: Large single-file state machine with globals and manual memory/state transitions; subtle edge cases likely in handshake/read/write/close lifecycle and session-cache behavior; explicitly marked diagnostic-only, not production-grade.

### `sources/security/gnutls/src/socket.c`
- Purpose: Shared socket/TLS transport helpers for multiple tools, including STARTTLS protocol negotiation shims.
- Important symbols/config: `socket_open_int()`, `socket_recv/send`, `socket_starttls()`, `socket_bye()`, service/port conversion helpers, transport wrappers for trace capture.
- Dependencies: POSIX sockets, GnuTLS transport/session APIs, optional STARTTLS protocol text flows.
- Integration role: Common connectivity layer used by command-line tools to avoid duplicated handshake/network logic.
- Risks/study notes: Many fatal `exit()` paths inside utility layer; STARTTLS negotiation is protocol-specific and minimally parsed; host canonicalization has corner cases (notably IPv6 host:port forms).

### `sources/security/gnutls/src/socket.h`
- Purpose: Public API and flags for socket helper subsystem.
- Important symbols: `socket_st` struct, `SOCKET_FLAG_*`, `socket_open*` macros, callback contract (`init_tls_session`, `do_handshake`).
- Dependencies: GnuTLS session/socket headers and consumer-provided session init/handshake.
- Integration role: ABI-style contract enabling each tool to supply policy while reusing transport mechanics.
- Risks/study notes: API mixes ownership/stateful fields in one struct; misuse (e.g., wrong flags vs callback behavior) can fail at runtime.

### `sources/security/gnutls/src/srptool-options.json`
- Purpose: CLI schema for SRP password/verifier tooling.
- Important options/config: group index (`--index`, default 3), username/passwd files, `--verify`, `--create-conf`, salt size.
- Dependencies: Generated macros consumed by `srptool.c`.
- Integration role: Defines workflows for SRP conf generation and user verifier management.
- Risks/study notes: Exposes legacy SRP operational model and local file management; security depends on correct file permissions and handling outside schema.

### `sources/security/gnutls/src/srptool.c`
- Purpose: SRP verifier management tool (`tpasswd`/`tpasswd.conf` generation, update, and password verification).
- Important symbols/config: `generate_create_conf()`, `crypt_int()`, `_srp_crypt()`, `verify_passwd()`, `read_conf_values()`.
- Dependencies: GnuTLS SRP primitives/base64 helpers, AutoOpts, POSIX account lookup/getpass, file rewrite helpers.
- Integration role: Administrative utility for SRP deployments used by GnuTLS SRP server auth paths.
- Risks/study notes: Temp-file lock approach is simple and race-prone; parsing is delimiter-dependent; static buffer in `_srp_crypt()` and heavy process-global flow limit robustness.

### `sources/security/gnutls/src/systemkey-tool-options.json`
- Purpose: CLI schema for system key-store utility.
- Important options/config: `--list`, `--delete <url>`, `--outfile`, `--[no-]outder`, debug.
- Dependencies: Consumed by `systemkey.c`.
- Integration role: Narrow command surface for interacting with platform-native key stores through GnuTLS.
- Risks/study notes: Small schema; real behavior/portability depends on backend support in `gnutls/system-keys`.

### `sources/security/gnutls/src/systemkey.c`
- Purpose: `systemkey-tool` main implementation for listing/deleting system keys.
- Important symbols/config: `cmd_parser()`, `systemkey_list()`, `systemkey_delete()`, output format toggles.
- Dependencies: GnuTLS system-keys iterator/delete APIs, AutoOpts, `certtool-common` for safe output file open.
- Integration role: Administrative wrapper over `gnutls_system_key_*` APIs.
- Risks/study notes: Output format variables are set but not materially used in current logic; tool is backend-dependent and may fail with unimplemented feature on unsupported systems.

