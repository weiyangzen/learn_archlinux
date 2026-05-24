# Research: sources/security/gnupg/dirmngr/dirmngr-client.w32-manifest.in

Source group: `group-026438-82f36279b643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/dirmngr/crlcache.c`
- **Purpose:** Core CRL cache engine for dirmngr: persistent index (`crls.d/DIR.txt`), per-issuer revocation DB files (`crl-<SHA1(issuer)>.db`), CRL parsing/verification, insertion, lookup, listing, reload.
- **Important symbols/config:** `DBDIR_D`, `DBDIRFILE`, `DBDIRVERSION`, `MAX_OPEN_DB_FILES`; `struct crl_cache_entry_s`; invalid flags `INVCRL_TOO_OLD`, `INVCRL_UNKNOWN_EXTN`; global `current_cache`.
- **Dependencies:** libksba (CRL/cert parsing), libgcrypt (hash/signature verify), cdb backend (`cdb.h`), dirmngr trust/validation (`validate_cert_chain`, `get_istrusted_from_client`), fetch layer (`crlfetch.c`), filesystem helpers.
- **Integration role:** Called by daemon commands (`--load-crl`, `--fetch-crl`, validation paths). `crl_cache_cert_isvalid` bridges certificate checks to revocation result codes.
- **Risks:** No explicit file locking in `update_dir` (commented FIXME), linear duplicate lookup cost, MD5 used for cache-file tamper check (integrity heuristic only), possible lifecycle edge in `unlock_db_file` deletion path (`FIXME: leak ENTRY?`), concurrent multi-process updates rely on merge heuristics.
- **Study notes:** Follow flow `crl_cache_insert -> crl_parse_insert -> finish_sig_check -> update_dir`; inspect trust-anchor conditional path (`user_trust_req`) and force-refresh throttling (`last_refresh + 30min`).

## `sources/security/gnupg/dirmngr/crlcache.h`
- **Purpose:** Public interface/types for CRL cache module.
- **Important symbols:** `crl_cache_result_t`, `crl_sig_result_t`, APIs like `crl_cache_isvalid`, `crl_cache_insert`, `crl_cache_reload_crl`.
- **Dependencies:** `ctrl_t`, `ksba_cert_t`, `ksba_reader_t`, `estream_t`, `gpg_error_t`.
- **Integration role:** Consumed by daemon main/server logic and validation code paths.
- **Risks:** Minimal; API stability matters because result enums are mapped to external error codes.
- **Study notes:** Match enum values with mappings in `crl_cache_cert_isvalid`.

## `sources/security/gnupg/dirmngr/crlfetch.c`
- **Purpose:** Fetch CRLs/certs over HTTP or LDAP, wrap them into `ksba_reader_t`, and provide unified close semantics.
- **Important symbols/config:** `reader_cb_context_s` for PEM-vs-DER detection and base64 decode; static `file_reader_map[MAX_FILE_READER]`; `no_crl_due_to_tor`.
- **Dependencies:** `http.h`, `ks_http_fetch`, LDAP wrapper APIs (`url_fetch_ldap`, `attr_fetch_ldap`, etc.), ksba reader API, Tor mode from `dirmngr.c`.
- **Integration role:** Upstream source provider for `crl_cache_reload_crl` and `--fetch-crl`; also used for cert lookup/fetch helpers.
- **Risks:** Global mapping table has fixed size with wait-loop; possible contention under many concurrent readers; protocol behavior differs in Tor mode (LDAP blocked).
- **Study notes:** Key lifecycle: `crl_fetch` registers context, `crl_close_reader` must be used (not bare `ksba_reader_release`) to prevent leaks.

## `sources/security/gnupg/dirmngr/crlfetch.h`
- **Purpose:** Fetch-layer API declarations for CRL and LDAP certificate retrieval.
- **Important symbols:** `crl_fetch`, `crl_fetch_default`, `start_cert_fetch`/`fetch_next_cert`, `fetch_cert_by_url`, `crl_close_reader`.
- **Dependencies:** dirmngr core types and LDAP types.
- **Integration role:** Boundary between revocation/cert logic and transport backends.
- **Risks:** Caller must respect lifecycle contracts (especially reader closing).
- **Study notes:** LDAP-specific symbols at end are cross-module linkage points.

## `sources/security/gnupg/dirmngr/dirmngr-client-w32info.rc`
- **Purpose:** Windows resource metadata for `dirmngr-client.exe`.
- **Important symbols/config:** `VERSIONINFO`, icon binding, string resources (`FileDescription`, `ProductVersion`), manifest resource inclusion.
- **Dependencies:** `../common/w32info-rc.h`.
- **Integration role:** Build-time packaging only.
- **Risks:** Metadata drift only.
- **Study notes:** No runtime logic.

## `sources/security/gnupg/dirmngr/dirmngr-client.c`
- **Purpose:** CLI client for talking to dirmngr via Assuan; supports ping, check/validate, cache-cert, lookup, load-crl, squid mode.
- **Important symbols/config:** option enum (`--ocsp`, `--lookup`, `--load-crl`, `--squid-mode`, `--pem`); `read_pem_certificate` state machine; `do_check/do_cache/do_validate/do_lookup/do_loadcrl`.
- **Dependencies:** libassuan, gpg-error/common helpers, dirmngr autostart (`start_new_dirmngr`).
- **Integration role:** User-facing control/diagnostic tool and integration point for external systems (Squid mode).
- **Risks:** Manual PEM parser complexity; command-string escaping correctness critical for Assuan commands; certificate size cap (20k) may reject unusual inputs.
- **Study notes:** Trace Assuan interaction callbacks (`inq_cert`, `status_cb`, `data_cb`) to understand protocol usage.

## `sources/security/gnupg/dirmngr/dirmngr-client.w32-manifest.in`
- **Purpose:** Windows manifest template for dirmngr-client.
- **Important symbols/config:** `assemblyIdentity`, supported OS GUIDs, `asInvoker`.
- **Dependencies:** build substitution of `@BUILD_VERSION@`.
- **Integration role:** Windows runtime compatibility metadata.
- **Risks:** Mostly packaging/compatibility declarations.
- **Study notes:** Static metadata only.

## `sources/security/gnupg/dirmngr/dirmngr-err.h`
- **Purpose:** Defines dirmngr-specific default gpg-error source.
- **Important symbols:** `GPG_ERR_SOURCE_DEFAULT  GPG_ERR_SOURCE_DIRMNGR`.
- **Dependencies:** `gpg-error.h`.
- **Integration role:** Ensures consistent error-source tagging across module.
- **Risks:** Include-order sensitivity (guarded by `#error` if already defined).
- **Study notes:** Included early in main daemon translation unit.

## `sources/security/gnupg/dirmngr/dirmngr-status.h`
- **Purpose:** Declares status output helper APIs from server layer.
- **Important symbols:** `dirmngr_status`, `dirmngr_status_printf`, `dirmngr_status_help`.
- **Dependencies:** `ctrl_t`, varargs formatting attributes.
- **Integration role:** Shared interface for daemon-to-client status lines.
- **Risks:** Format-string misuse risks in callers.
- **Study notes:** Implementations live in `server.c` (not included here).

## `sources/security/gnupg/dirmngr/dirmngr-w32info.rc`
- **Purpose:** Windows resource metadata for `dirmngr.exe`.
- **Important symbols/config:** version fields, icon, manifest inclusion.
- **Dependencies:** shared `w32info-rc.h`.
- **Integration role:** Packaging metadata.
- **Risks:** Metadata consistency only.
- **Study notes:** No execution logic.

## `sources/security/gnupg/dirmngr/dirmngr.c`
- **Purpose:** Main daemon entrypoint: option/config parsing, module initialization, daemon/server modes, socket lifecycle, signal/timer housekeeping, command dispatch for CLI modes.
- **Important symbols/config:** huge option table; Tor mode state machine (`TOR_MODE_*`); defaults (`DEFAULT_*`); `parse_rereadable_options`; connection loop `handle_connections`; housekeeping (`HOUSEKEEPING_INTERVAL`).
- **Dependencies:** Assuan sockets/protocol, nPth threading, DNS/HTTP/keyserver subsystems, cache modules (`certcache`, `crlcache`), optional LDAP stack.
- **Integration role:** Central orchestrator for dirmngr runtime, including foreground server, daemon, `--fetch-crl`, `--list-crls`, `--flush`, and gpgconf integration.
- **Risks:** Global mutable `opt` shared across threads; reread path notes known memory leaks for string options; shutdown and socket removal race handling is complex; platform-specific divergence (Unix vs Windows vs inotify).
- **Study notes:** For behavior tracing, follow `main -> initialize_modules -> handle_connections` and `dirmngr_sighup_action` reinit path.

## `sources/security/gnupg/dirmngr/dirmngr.h`
- **Purpose:** Core shared header for dirmngr types, globals, flags, and cross-module APIs.
- **Important symbols/config:** global `opt` struct (network, LDAP, OCSP, debug, proxy, timeouts, ignore lists); debug bitmasks; `server_control_s`; compatibility flags.
- **Dependencies:** libgcrypt, ksba, common framework headers, dirmngr status/http types.
- **Integration role:** Contract hub across daemon components.
- **Risks:** Large global state surface; many modules depend on exact `opt` semantics.
- **Study notes:** `server_control_s` is key per-request state; distinguish global policy (`opt`) from per-connection overrides (`ctrl_t`).

## `sources/security/gnupg/dirmngr/dirmngr.w32-manifest.in`
- **Purpose:** Windows manifest template for dirmngr daemon binary.
- **Important symbols/config:** assembly identity, supported OS matrix, `asInvoker`.
- **Dependencies:** build-time version substitution.
- **Integration role:** Windows runtime metadata.
- **Risks:** Static packaging detail.
- **Study notes:** Description string says “Archive tool” (possibly stale wording).

## `sources/security/gnupg/dirmngr/dirmngr_ldap-w32info.rc`
- **Purpose:** Windows resource metadata for `dirmngr_ldap.exe`.
- **Important symbols/config:** version info, product strings, manifest.
- **Dependencies:** shared resource macros.
- **Integration role:** Packaging only.
- **Risks:** Metadata drift only.
- **Study notes:** No functional logic.

## `sources/security/gnupg/dirmngr/dirmngr_ldap.c`
- **Purpose:** Standalone LDAP helper executable used by dirmngr for directory queries and attribute retrieval.
- **Important symbols/config:** options (`--host`, `--proxy`, `--starttls`, `--ldaptls`, `--multi`, `--attr`, `--timeout`); `connect_ldap`; `fetch_ldap`; `print_ldap_entries`; alarm-based timeout logic.
- **Dependencies:** system LDAP APIs (OpenLDAP or WinLDAP), gpg common libs, `ldap-misc.h` parser helpers.
- **Integration role:** External helper process abstraction for LDAP operations, reducing daemon-side LDAP complexity.
- **Risks:** Uses deprecated LDAP APIs on some platforms; timeout via alarm/thread exit is blunt (`_exit(10)`); output framing in `--multi` is custom binary protocol and must match caller expectations.
- **Study notes:** Understand output markers (`I/A/V/E`) if analyzing caller-side parser behavior.

## `sources/security/gnupg/dirmngr/dirmngr_ldap.w32-manifest.in`
- **Purpose:** Windows manifest template for LDAP helper.
- **Important symbols/config:** assembly identity + OS compatibility + execution level.
- **Dependencies:** build substitution macros.
- **Integration role:** Packaging/runtime metadata.
- **Risks:** None beyond Windows compatibility declarations.
- **Study notes:** Static file, no runtime code path.

