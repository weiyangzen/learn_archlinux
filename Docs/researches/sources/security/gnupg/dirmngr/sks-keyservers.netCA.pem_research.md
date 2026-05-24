# Research: sources/security/gnupg/dirmngr/sks-keyservers.netCA.pem

Source group: `group-026441-f7d810a69f94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/dirmngr/ldap.c`
- **Purpose:** Core LDAP fetch path for DirMngr: URL-based LDAP queries, attribute/certificate retrieval, LDAP filter construction, and streamed parsing of `ldap-wrapper` multi-record output.
- **Important symbols/config:** `run_ldap_wrapper`, `url_fetch_ldap`, `attr_fetch_ldap`, `start_cert_fetch_ldap`, `fetch_next_cert_ldap`, `cert_fetch_context_s`; uses `opt.ldap_proxy`, `opt.ldaptimeout`, `opt.add_new_ldapservers`, per-server flags (`starttls`, `ldap_over_tls`, `ntds`, `areconly`).
- **Dependencies:** `ldap-wrapper.h` process bridge, `ldap-url.h` parser, `ldapserver.h` iterator, `ksba_reader_t` stream IO, global `opt` from `dirmngr.h`.
- **Integration role:** Backend for certificate lookup flows used by server command handlers (`LOOKUP`, CRL/cert fetch paths). Bridges server config/session LDAP settings into executable LDAP queries.
- **Risks:** Dynamic server-list growth (`add_new_ldapservers`) is acknowledged as DoS-prone; filter support is partial (`#` issuer/serial path unfinished); TLS mode can be downgraded per server config; truncated result handling is subtle (`GPG_ERR_TRUNCATED` via stateful flag).
- **Study notes:** Multi-record framing parser is key (`A` attribute, `V` value, `E` error/meta records). Escaping uses two schemes: RFC2254 (`*()\\`) and custom extended-filter escaping (`&` doubling).

### `sources/security/gnupg/dirmngr/ldapserver.c`
- **Purpose:** Parse/free LDAP server definitions from colon-delimited config lines.
- **Important symbols/config:** `ldapserver_parse_one`, `ldapserver_list_free`; flags `starttls|ldaptls|plain`, `ntds`, `areconly`, `upload`.
- **Dependencies:** `strtokenize`, `ascii_strcasecmp`, logging/error helpers, `ldap_server_t` from `dirmngr.h`.
- **Integration role:** Used by command/config ingestion to build runtime server lists consumed by LDAP fetch code.
- **Risks:** `atoi` parsing is permissive; unknown flags are ignored (logged only), which can mask typos.
- **Study notes:** Password is zeroized before free, which is one of the few explicit secret-handling safeguards in this subset.

### `sources/security/gnupg/dirmngr/ldapserver.h`
- **Purpose:** LDAP server parsing API + inline iterator that merges session LDAP servers and global LDAP servers.
- **Important symbols/config:** `struct ldapserver_iter`, `ldapserver_iter_begin/next/end_p`, `ldapserver_parse_one`.
- **Dependencies:** `get_ldapservers_from_ctrl` from server layer; global `opt.ldapservers`.
- **Integration role:** Common traversal primitive used by LDAP fetchers and command handlers.
- **Risks:** Iterator order (session first, then global) affects precedence and failure behavior.
- **Study notes:** Inline iterator avoids allocation and centralizes fallback behavior across callers.

### `sources/security/gnupg/dirmngr/loadswdb.c`
- **Purpose:** Fetch, verify, and atomically refresh `swdb.lst` from `https://versions.gnupg.org/`.
- **Important symbols/config:** `dirmngr_load_swdb`, `time_of_saved_swdb`, `fetch_file`, `verify_status_cb`; metadata keys `.filedate`, `.verified`.
- **Dependencies:** HTTP fetch (`ks_http_fetch`), external verification via `gpgv` (`gnupg_exec_tool_stream`), file/path helpers, `copy_stream` from `misc.c`.
- **Integration role:** Implements `LOADSWDB` command in server; keeps software version metadata current with signature validation.
- **Risks:** Trust anchors depend on local `distsigkey.gpg`; update cadence logic is stateful (`static` lastcheck/not_older_than) and process-local; memory buffer cap is 64KiB (intentional, but hard limit).
- **Study notes:** Update policy uses randomized 5–7 day interval plus 1-hour local recheck throttle and 3-hour recent-verify guard.

### `sources/security/gnupg/dirmngr/misc.c`
- **Purpose:** Utility layer for hex/serial handling, S-expression conversion, cert fingerprint/log output, URL host parsing, stream helpers, and armoring.
- **Important symbols/config:** `unhexify`, `serial_hex`, `serial_to_buffer`, `canon_sexp_to_gcry`, `get_fingerprint_hexstring(_colon)`, `host_and_port_from_url`, `create_estream_ksba_reader`, `armor_data`, `copy_stream`.
- **Dependencies:** Libgcrypt (`gcry_*`), KSBA (`ksba_*`), estream, utility macros.
- **Integration role:** Shared by OCSP, server command handlers, and network fetch paths.
- **Risks:** SHA-1 is still used for fingerprints/hashes in several helpers; some parsing helpers are intentionally permissive (e.g., `unhexify` stops on non-hex).
- **Study notes:** `remove_percent_escapes` rejects encoded NUL via length mismatch check in `host_and_port_from_url`, which is a notable input-hardening detail.

### `sources/security/gnupg/dirmngr/misc.h`
- **Purpose:** Public declarations for `misc.c` helpers.
- **Important symbols/config:** API includes cert logging, URL parsing, armor, stream-copy, fingerprinting.
- **Dependencies:** Types from dirmngr/KSBA/Libgcrypt/http layers.
- **Integration role:** Cross-module utility contract.
- **Risks:** Header exposes SHA-1-based helper APIs, reinforcing legacy digest usage in callers.
- **Study notes:** Good map of common utility entry points used by dirmngr subsystems.

### `sources/security/gnupg/dirmngr/ocsp.c`
- **Purpose:** Full OCSP transaction and verification pipeline: build request, HTTP POST, parse response, verify signature, evaluate status/timing.
- **Important symbols/config:** `ocsp_isvalid`, `do_ocsp_request`, `check_signature(_core)`, `validate_responder_cert`, `release_ctrl_ocsp_certs`; limits `MAX_RESPONSE_SIZE=65536`; options around Tor, OCSP responder selection, time skew windows.
- **Dependencies:** `http.c`, KSBA OCSP APIs, cert cache/lookup (`certcache`, `validate`, server inquiry helpers), Libgcrypt signature verification.
- **Integration role:** Backend for `ISVALID --only-ocsp` / `CHECKOCSP`; complements CRL-based validation.
- **Risks:** OCSP disabled in Tor mode by design (privacy concern); responder-cert trust model can defer validity to client (`ONLY_VALID_IF_CERT_VALID` status); handling of redirects limited; stale/future responder times produce conflicts.
- **Study notes:** Supports signer pinning via configured OCSP signer fingerprint list; otherwise performs responder-ID based certificate discovery from embedded OCSP certs + cache.

### `sources/security/gnupg/dirmngr/ocsp.h`
- **Purpose:** OCSP public interface for dirmngr.
- **Important symbols/config:** `ocsp_isvalid`, `release_ctrl_ocsp_certs`.
- **Dependencies:** `ctrl_t`, `ksba_cert_t`, isotime types.
- **Integration role:** Called mainly from server command handlers.
- **Risks:** Small API surface pushes complexity into `ocsp.c`, so callers must rely on status side effects for detail.
- **Study notes:** Function signature includes optional revoked-at/reason outputs used to emit `REVOCATIONINFO`.

### `sources/security/gnupg/dirmngr/server.c`
- **Purpose:** Assuan command server for dirmngr: session control, command registration/dispatch, client inquiries, LDAP/OCSP/CRL/keyserver/WKD/DNS operations.
- **Important symbols/config:** `start_command_handler`, command handlers (`cmd_lookup`, `cmd_isvalid`, `cmd_keyserver`, `cmd_wkd_get`, etc.), `server_local_s` session state, `data_line_write` logging controls, `ensure_keyserver`, `get_cert_local*` inquiry bridge.
- **Dependencies:** Nearly all dirmngr subsystems: CRL cache/fetch, OCSP, LDAP wrappers, keyserver engines, DNS tools, Assuan IPC.
- **Integration role:** Central orchestration and IPC boundary between clients (e.g., gpg/gpgsm) and backend services.
- **Risks:** Very large monolithic file with many responsibilities; command behaviors rely on shared mutable `ctrl` and global `opt`; strict size limits (`MAX_CERT_LENGTH`, `MAX_KEYBLOCK_LENGTH`) are defensive but can reject edge inputs.
- **Study notes:** Session-level override lists (`LDAPSERVER`, `KEYSERVER`) coexist with globals; careful command-specific fallback logic (e.g., OCSP->CRL in `ISVALID`) is critical to behavior.

### `sources/security/gnupg/dirmngr/sks-keyservers.netCA.pem`
- **Purpose:** Bundled PEM CA cert for historical SKS keyserver network trust.
- **Important symbols/config:** Static X.509 blob (`CN=sks-keyservers.net CA`), validity appears to end in 2022 from embedded dates.
- **Dependencies:** Consumed by TLS/keyserver-related test or legacy trust flows if referenced.
- **Integration role:** Data asset, not executable logic.
- **Risks:** Appears expired/legacy; if still used, could fail validation or represent stale trust assumptions.
- **Study notes:** Useful artifact when tracing historical HKPS/SKS support and migrations away from SKS infrastructure.

### `sources/security/gnupg/dirmngr/t-dns-stuff.c`
- **Purpose:** Standalone test/tool for DNS helper module (`dns-stuff.c`) covering CERT/SRV/CNAME and address resolution paths.
- **Important symbols/config:** CLI switches (`--cert`, `--srv`, `--cname`, `--use-tor`, resolver mode toggles), calls to `get_dns_cert`, `get_dns_srv`, `get_dns_cname`, `resolve_dns_name/addr`.
- **Dependencies:** DNS subsystem + common utility/logging.
- **Integration role:** Developer regression/debug utility, not production command path.
- **Risks:** Network-dependent test behavior; outputs diagnostic strings rather than strict assertions for many branches.
- **Study notes:** Good quick probe tool for resolver mode interactions (standard/recursive/Tor).

### `sources/security/gnupg/dirmngr/t-http-basic.c`
- **Purpose:** Regression tests for HTTP redirect URL preparation logic.
- **Important symbols/config:** `test_http_prepare_redirect`, table-driven cases for `http_prepare_redirect`.
- **Dependencies:** `http.h`, test harness (`t-support.h`).
- **Integration role:** Guards WKD/HTTP redirect hardening assumptions.
- **Risks:** Focused on one function; broader HTTP behaviors are out of scope.
- **Study notes:** Includes security-relevant malformed location tests and restricted-redirect behavior checks.

### `sources/security/gnupg/dirmngr/t-http.c`
- **Purpose:** Manual/diagnostic HTTP client test for URI parsing, TLS setup, response handling, and optional Tor/proxy flags.
- **Important symbols/config:** CLI flags (`--force-tls`, `--force-tor`, `--no-verify`, `--cacert`, `--timeout`), TLS callbacks, `http_open_document`.
- **Dependencies:** `http.c`, DNS subsystem, TLS backend (`ntbtls` or `gnutls`), Assuan socket wrappers.
- **Integration role:** Integration-style developer test harness.
- **Risks:** Optional `--no-verify` bypasses cert validation; output-oriented and manually interpreted.
- **Study notes:** Useful reference for initializing HTTP session flags and inspecting parsed URI fields.

### `sources/security/gnupg/dirmngr/t-ldap-misc.c`
- **Purpose:** Unit tests for LDAP extended filter parser behavior.
- **Important symbols/config:** `test_ldap_parse_extfilter`; validates base/filter/scope extraction and syntax errors.
- **Dependencies:** `ldap-misc.h`, `gpg-error`, test support macros.
- **Integration role:** Regression coverage for extended filter syntax used by LDAP query code.
- **Risks:** Limited to parser semantics; does not test end-to-end LDAP querying.
- **Study notes:** Documents escaping contract (`&&` for literal `&`) and accepted scopes (`base/one/sub`).

### `sources/security/gnupg/dirmngr/t-ldap-parse-uri.c`
- **Purpose:** Regression tests for LDAP URI detection/parsing and LDAP filter escaping.
- **Important symbols/config:** `test_ldap_uri_p`, `test_ldap_parse_uri`, `test_ldap_escape_filter`.
- **Dependencies:** `ldap-parse-uri.h`, HTTP parsed URI types, test harness.
- **Integration role:** Protects URI handling used by LDAP keyserver/query code.
- **Risks:** Fixed test vectors; may miss unusual URI edge cases.
- **Study notes:** Confirms defaults (`ldap` 389, `ldaps` 636) and bind/password query extraction behavior.

### `sources/security/gnupg/dirmngr/t-support.c`
- **Purpose:** Test stub implementations for otherwise server-bound symbols.
- **Important symbols/config:** Stub `dirmngr_status_printf` returning success.
- **Dependencies:** test build links against dirmngr headers.
- **Integration role:** Decouples module tests from full server runtime.
- **Risks:** Stub can hide status-reporting failures in tests that rely on side effects.
- **Study notes:** Minimal shim only; useful when mapping unresolved symbols during test-target linking.

### `sources/security/gnupg/dirmngr/t-support.h`
- **Purpose:** Shared test macros/helpers (`DIM`, `fail`, `pass`) for dirmngr test programs.
- **Important symbols/config:** `fail(a)` exits immediately with location+test id.
- **Dependencies:** stdio/stdlib only.
- **Integration role:** Lightweight consistency layer across regression tests.
- **Risks:** Immediate-exit style gives first failure only.
- **Study notes:** Older-style C test harness, intentionally simple and dependency-light.

### `sources/security/gnupg/dirmngr/tls-ca.pem`
- **Purpose:** PEM CA certificate fixture used by HTTP/TLS test tooling.
- **Important symbols/config:** Certificate labeled `UTN-USERFirst-Hardware`, embedded validity appears to end in 2019.
- **Dependencies:** Referenced by `t-http.c` as default CA file (`tls-ca.pem`).
- **Integration role:** Test data for TLS verification flows.
- **Risks:** Expired cert makes it unsuitable for modern trust validation except as deterministic fixture.
- **Study notes:** Indicates this test asset is for controlled regression behavior, not production trust roots.

