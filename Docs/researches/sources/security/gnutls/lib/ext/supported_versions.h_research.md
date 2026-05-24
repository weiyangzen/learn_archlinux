# Research: sources/security/gnutls/lib/ext/supported_versions.h

Source group: `group-026655-4bdaec4515d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/ext/srp.c`
- **Purpose**: Implements TLS SRP extension (ID `12`) plumbing for ClientHello/ServerHello state, including serialization of per-session SRP username/password state.
- **Important symbols/config**:
  - `ext_mod_srp`: extension registration (`GNUTLS_EXTENSION_SRP`, TLS/DTLS, client hello).
  - `_gnutls_srp_send_params()`: client-side emission of SRP username (1-byte length prefix).
  - `_gnutls_srp_recv_params()`: server-side parse and storage of client username.
  - `_gnutls_srp_pack/_unpack/_deinit_data`: session resumption/state transfer lifecycle.
  - `have_srp_ciphersuites()`: gates sending extension on SRP KX availability.
- **Dependencies**: `hello_ext` private-data APIs, SRP credential retrieval (`_gnutls_get_cred(...GNUTLS_CRD_SRP)`), buffer macros (`BUFFER_*`, `_gnutls_buffer_append_*`), KX enums from algorithms/auth layers.
- **Integration role**: Bridges configured SRP credentials/callback into handshake extension bytes and stores parsed values for later SRP key-exchange/auth code.
- **Risks/edge cases**:
  - Username truncated to 255 bytes on wire (`MIN(strlen,255)`), but full string duplicated in memory.
  - If malloc for username fails in server recv path, `priv` is still attached without explicit error return (username may be NULL).
  - Sensitive password kept in heap as plain C string until extension cleanup; no explicit zeroization.
- **Study notes**: Track where `GNUTLS_EXTENSION_SRP` private data is consumed in `auth/srp_kx.*` to confirm lifecycle and secrecy handling.

### `sources/security/gnutls/lib/ext/srp.h`
- **Purpose**: Declares SRP extension interface and shared SRP KX helper macro.
- **Important symbols/config**:
  - `IS_SRP_KX(kx)` macro for SRP-family KX checks.
  - `srp_ext_st { char *username; char *password; }`.
  - `ext_mod_srp` extern under `#ifdef ENABLE_SRP`.
- **Dependencies**: `hello_ext.h`, KX enum constants.
- **Integration role**: Contract between SRP extension implementation and other handshake/auth code that needs SRP extension state.
- **Risks/edge cases**: Struct stores raw password pointer/string with no built-in scrubbing policy.
- **Study notes**: Verify all `srp_ext_st` producers/consumers obey ownership rules (especially callback-provided strings).

### `sources/security/gnutls/lib/ext/srtp.c`
- **Purpose**: Implements DTLS-SRTP extension (ID `14`) negotiation, profile mapping APIs, MKI handling, and SRTP key extraction helper.
- **Important symbols/config**:
  - `ext_mod_srtp`: validity includes ClientHello, EE, TLS1.2 ServerHello.
  - `profile_names[]`: canonical mapping of SRTP profile IDs, names, key/salt lengths.
  - Public APIs: `gnutls_srtp_get/set_profile*`, `gnutls_srtp_get/set_mki`, `gnutls_srtp_get_keys`, profile name/id lookup helpers.
  - Internal parse/emit: `_gnutls_srtp_recv_params`, `_gnutls_srtp_send_params`.
  - State persistence: `_gnutls_srtp_pack/_unpack`.
- **Dependencies**: hello extension private storage, PRF (`gnutls_prf` with label `"EXTRACTOR-dtls_srtp"`), numeric/buffer macros, SRTP profile enums.
- **Integration role**: Central SRTP negotiation state machine; exposes selected profile and derived keying material to DTLS-SRTP consumers (e.g., media stack integration).
- **Risks/edge cases**:
  - `gnutls_srtp_set_profile()` silently saturates at `MAX_SRTP_PROFILES` but still writes `profiles[profiles_size-1]`; behavior depends on prior size (possible repeated overwrite semantics).
  - `_gnutls_srtp_unpack()` pops `selected_profile` before `mki_received`, while pack writes `mki_received` first; field order mismatch looks suspicious for resumed-session state compatibility.
  - Duplicate profiles are not deduplicated.
- **Study notes**: Validate pack/unpack field order against current branch history/tests; likely high-value audit point.

### `sources/security/gnutls/lib/ext/srtp.h`
- **Purpose**: Defines SRTP extension private state and constants.
- **Important symbols/config**:
  - `MAX_SRTP_PROFILES 4`.
  - `srtp_ext_st`: profiles list, selected profile, MKI buffer (`256` bytes), MKI metadata.
  - `ext_mod_srtp` extern.
- **Dependencies**: `hello_ext.h`, `gnutls_srtp_profile_t`.
- **Integration role**: Shared data schema used by SRTP extension send/recv and public SRTP API methods.
- **Risks/edge cases**: Fixed-size arrays require strict bounds discipline in all mutators.
- **Study notes**: Check all writes to `profiles_size` and `mki_size` for saturation correctness.

### `sources/security/gnutls/lib/ext/status_request.c`
- **Purpose**: Implements OCSP stapling (`status_request`, TLS extension ID `5`) for client request signaling and server certificate-status message send/receive.
- **Important symbols/config**:
  - `ext_mod_status_request`: parse at `_GNUTLS_EXT_TLS_POST_CS` to align with cert selection timing.
  - `status_request_ext_st`: `sresp` (server response payload), `expect_cstatus` (client expects cert-status handshake msg).
  - Client API: `gnutls_ocsp_status_request_enable_client()`.
  - Handshake helpers: `_gnutls_send_server_certificate_status()`, `_gnutls_recv_server_certificate_status()`, `_gnutls_parse_ocsp_response()`.
- **Dependencies**: credential subsystem (`GNUTLS_CRD_CERTIFICATE`), handshake send/recv buffer APIs, cert auth info storage (`cert_auth_info_t`), OCSP callback hooks in `session->internals`.
- **Integration role**: Connects TLS extension negotiation to actual stapled OCSP message transmission and storage in certificate auth info.
- **Risks/edge cases**:
  - Server-side behavior intentionally returns empty/no extension when no valid response; compatibility notes indicate legacy behavior constraints.
  - OCSP response expiry check only done for preselected entry path.
  - Client parser tolerates unknown `status_type` as non-fatal (logs and returns 0), which may mask peer oddities.
- **Study notes**: Follow how `selected_ocsp` / callback fields are populated to understand policy for multi-cert chains and TLS 1.3 multi-OCSP path.

### `sources/security/gnutls/lib/ext/status_request.h`
- **Purpose**: Declares status_request extension module and OCSP certificate-status handshake helper interfaces.
- **Important symbols/config**:
  - `STATUS_REQUEST_TLS_ID 5`.
  - Externs: `ext_mod_status_request`, `_gnutls_send_server_certificate_status`, `_gnutls_recv_server_certificate_status`, `_gnutls_parse_ocsp_response`.
- **Dependencies**: `hello_ext.h`.
- **Integration role**: Public internal header for handshake/ext modules to call OCSP stapling support functions.
- **Risks/edge cases**: None in header itself; correctness depends on strict call sequencing in handshake state machine.
- **Study notes**: Cross-check call sites in handshake code to confirm `expect_cstatus` synchronization.

### `sources/security/gnutls/lib/ext/supported_groups.c`
- **Purpose**: Implements Supported Groups extension (TLS ID `10`, formerly supported elliptic curves), handling client advertisement and server group selection logic (including FFDHE and hybrid groups).
- **Important symbols/config**:
  - `ext_mod_supported_groups`: enabled for ClientHello, EE, TLS1.2 ServerHello.
  - `get_min_dh()`: derives minimum acceptable DH bits from active credentials’ `dh_sec_param`.
  - `_gnutls_supported_groups_recv_params()`: server-side parse + candidate selection (`cand_group`, `cand_ec_group`, `cand_dh_group`), with optional server precedence.
  - `_gnutls_supported_groups_send_params()`: client emits priority-ordered group list.
  - `_gnutls_session_supports_group()`: membership check against session priorities.
- **Dependencies**: priorities/group tables, group lookup (`_gnutls_tls_id_to_group`), auth credential types (cert/psk/anon), macros for EC/hybrid detection.
- **Integration role**: Early handshake negotiation input feeding key share / KX group decisions and FFDHE capability flags (`HSK_HAVE_FFDHE`).
- **Risks/edge cases**:
  - Selection logic is complex across EC/DH/hybrid and precedence modes; regression risk in mixed priority sets.
  - Unknown groups are ignored (good for extensibility) but may hide interop mismatches without stronger signaling.
  - Hybrid-group preference uses `MIN(serv_ec_idx, serv_dh_idx)` style comparisons with `-1` sentinel values; deserves careful reasoning/tests.
- **Study notes**: Add focused tests for precedence toggles and mixed EC+FFDHE+hybrid lists to validate candidate selection determinism.

### `sources/security/gnutls/lib/ext/supported_groups.h`
- **Purpose**: Header for Supported Groups extension module and group-support query.
- **Important symbols/config**:
  - `ext_mod_supported_groups` extern.
  - `_gnutls_session_supports_group(session, group)` declaration.
- **Dependencies**: `hello_ext.h`.
- **Integration role**: Shared interface for handshake/KX code to test negotiated/configured group availability.
- **Risks/edge cases**: Minimal at header level.
- **Study notes**: Verify all consumers use this helper rather than duplicating group list scans.

### `sources/security/gnutls/lib/ext/supported_versions.c`
- **Purpose**: Implements TLS Supported Versions extension (ID `43`) for TLS 1.3-style version negotiation on both client and server paths.
- **Important symbols/config**:
  - `ext_mod_supported_versions`: parse point `GNUTLS_EXT_VERSION_NEG` (forced early).
  - `supported_versions_send_params()`:
    - Client sends list from `_gnutls_write_supported_versions()` (8-bit length prefix).
    - Server sends selected `{major,minor}` only for TLS1.3 semantics.
  - `supported_versions_recv_params()`:
    - Server selects highest mutually supported advertised version (ignores client order by design, issue `#837` rationale).
    - Client validates selected version is TLS1.3 semantic and negotiates via `_gnutls_negotiate_version`.
  - `have_creds_for_tls13()` gating on both sides for extension usage.
- **Dependencies**: version registry helpers (`nversion_to_entry`, `_gnutls_version_max`, `get_version`), handshake utilities (`set_adv_version`, `_gnutls_gen_server_random`), credential capability checks.
- **Integration role**: Core entry point for TLS1.3 negotiation, while intentionally leaving <=TLS1.2 negotiation to legacy code path.
- **Risks/edge cases**:
  - If credentials incompatible with TLS1.3, extension is omitted, forcing fallback behavior; easy to misread during debugging.
  - Server skips parsing when max version lacks `tls13_sem`; mixed-version configs need careful testing.
  - Strict length checks can terminate handshake on malformed but non-malicious extension payloads (expected, but interop-sensitive).
- **Study notes**: Correlate with ClientHello legacy_version handling and downgrade sentinel generation path (`_gnutls_gen_server_random`).

### `sources/security/gnutls/lib/ext/supported_versions.h`
- **Purpose**: Declares Supported Versions extension module symbol.
- **Important symbols/config**: `extern const hello_ext_entry_st ext_mod_supported_versions;`
- **Dependencies**: `hello_ext.h`.
- **Integration role**: Registration link for extension subsystem initialization.
- **Risks/edge cases**: None in header itself.
- **Study notes**: None beyond ensuring module registration order keeps version parsing before other TLS extensions.

